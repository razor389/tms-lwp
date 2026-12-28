# L40-02d · The half derivative in the high comparison

26 December 2026 · [Card](L40.md) · [Notation](../notes/notation.md)

**Independent calculation for review.** Both bounds close at
$Y=B^{1/2}_{2,1}$. Pair the two observations at the same
weight $\sigma=5/8$ in L25 and keep the output
projection in the conversion from covariant derivatives.

## 1. Statement and mixed norms

Take $r=7/4$, $\gamma=3/4$, $b=A-1>3/4$ finite. Use the spatial
blocks of the conventions, $\mu_j=2^j$, $j\ge0$, including the ball.
Write $Y[K],X_b(K)$ for the $\ell^1,\ell^2$ norms respectively of
$\mu_j^{1/2}\sup_K\|P_j g\|_2,\mu_j^b\sup_K\|P_j g\|_2$.
Use $Y,H^b$ on a face. In the L39 slice-preserving plane chart take
$|p|\le A_1$, $Q_p\ge q_1>0$, $P=p+C_p^Tq$, $\ell=C_p^{-T}p$,
$q=dF$ a smooth L27 solution on $I=[-1,1]$ with sufficiently
small $\|q(0)\|_{H^r}$. Then $Q=Q(P)\ge3Q_p/4$,
$a_q=Q^{-1/2}$, $\mathbf g=m+\ell\otimes q+q\otimes\ell+q\otimes q$,
$H=\mathbf g^{-1}$, $T=-nHdt$, $n=(-H^{00})^{-1/2}$,
$\partial_t=nT+\beta_{\rm sh}$, $\beta_{\rm sh}^i=n^2H^{0i}$.
Use positive component norms with $dt,dx$,
$n\,dt\,d\mu_g=\sqrt{Q/Q_p}\,dt\,dx$. On either closed half $K$ set
$$
 \begin{gathered}
 A^{\alpha\eta}=H^{\alpha\eta}/H^{00},\quad
 D=A^{\alpha\eta}\partial_{\alpha\eta},\quad
 L_qv=\partial_\alpha(a_q H^{\alpha\eta}\partial_\eta v),\\
 F_S=\|dv(0)\|_S+\|L_qv\|_{L^1_K S},\quad
 J_S=\|dy(0)\|_S+\|Dy\|_{L^1_K S},\quad S=Y,H^b ,\\
 E_a=\|q\|_{X_{a+1}}+\|\partial q\|_{X_a}
       \lesssim_a\|q(0)\|_{H^{a+1}}\quad(a=\gamma,b),\qquad E=E_\gamma .
 \end{gathered}
$$
The last estimate is L31. For smooth Sobolev gradients I obtain
$$
 \|dv\|_{Y[K]}\lesssim F_Y,\qquad
 \|dv\|_{X_b(K)}\lesssim_b F_{H^b}+\|q(0)\|_{H^{b+1}} F_Y .          \tag{1}
$$
The lower threshold is fixed independently of $b$, higher norms,
cutoffs and direction. Constants allow the plane bounds and profiles.

For $z=dy$, $M=\|z(t)\|_Y$, $M_b=\|z(t)\|_{H^b}$ put
$$
 x_j=\mu_j^\sigma\|P_jq\|_\infty,\quad
 Z_j=\mu_j^{-\sigma}\|P_j z\|_\infty,\quad
 B=\|x\|_{\ell^2},\quad Z=\|(Z_j)\|_{\ell^2}.
$$
First test $L^\infty_tL^2_x$ on the highest graph derivative
and $L^2_tL^\infty_x$ on each remaining differentiated graph
and variation, for the $L^1_tL^2_x$ source. At top frequency
$\mu_k$ with lower indices $l,j\le k$, the spare derivative
gives $\mu_k^{-1}\mu_l^{1-\sigma}\mu_j^\sigma x_l Z_j$.
At $\sigma=1/2$, L39 eq:st-count at the matching input allows
$\sqrt{1+j}\mu_j^{1/6}$ relative to the half-order datum.
Instead L25 eq:cnt-scales, eq:cnt-fixed and Lemma 3 give
$$
 \sigma=5/8,\quad \beta_{\rm opt}=8/13,\quad \alpha=3/13,\quad
 \gamma-\sigma-\alpha/2=1/104,\quad
 \|B\|_{L^2_K}\lesssim\|q(0)\|_{H^r},\quad
 N_j\lesssim1+\mu_j^{3/13}.
$$
Here the cutoff index is $\lfloor 8j/13\rfloor$. Take the
fixed reserve for this gap. In L39 eq:st-count apply L25
eq:cnt-times with these pieces to $dy$ and each Hessian column.
The Hessian energy and the projected frame errors there still
use $B_{1/2}\le B$. The count enters only in summing squares
of the observations over pieces. Thus for a homogeneous wave
with $z(s)=P_k z_*$ from both Cauchy entries projected at $k$,
at any $s\in K$, with $\lambda=\mu_j$,
$$
 \sqrt\lambda\sup_K\|P_j z\|_2+
 \frac{\lambda^{1/104}}{\sqrt{1+j}}\|Z_j\|_{L^2_K}
 \lesssim 2^{-|j-k|/2}\sqrt{\mu_k}\|P_k z_*\|_2 .
$$
Indeed use $\min(1,2^{k-j})$ from the two energies and
$1+\alpha/2-\sigma-1/2=-1/104$. Use Bernstein on the ball.
Sum over $k,j$ and integrate homogeneous impulses with zero
height and velocity $Dy(s)$, restricted to their traversals.
The time coefficient is one. Minkowski gives
$$
 \|dy\|_{Y[K]}+\|Z\|_{L^2_K}\lesssim J_Y .                          \tag{2}
$$

For the angular accounting in this input, the L23 rows are
$T_\pm,\lambda^{-1}dT_\pm$ with radial annular cutoff,
phase $\pm\rho\widetilde u$, $\omega=\pm\xi/\rho$.
In $d\xi=\rho^2d\rho\,d\omega$ a cap of aperture $\theta$
costs $C\lambda^{3/2}\theta$ per unit $L^2_\xi$ input by volume,
since differentiation contributes $\rho/\lambda$ and a bounded
phase differential. A flat bump of constant sign at launch attains
this order. L23 eq:disp-kernel bounds the cap kernel by
$C\lambda^3\min(\theta^2,(1+\lambda|t-s|)^{-1})$.
Sum a partition with $\sum_\kappa|\chi_\kappa|^2=1$ inside
$TT^*$ before this bound, giving the full angular integral and
$C\lambda\sqrt{\log(1+\lambda d)}$ on a piece of length $d$.
L24 transfers both signs and the stationary modes to the actual
projected forms. Neither the graph nor the variation is represented
against a second field on an optical sheet. No characteristic
flux estimate is needed for either observation.

## 2. High scalar source and integer orders

I use [L40-01](L40-01-energy.md) (2), (5) for the homogeneous
scalar, with $b=m+\delta$, $m=\lfloor b\rfloor$, $0\le\delta<1$.
For $m=0$ apply (2) there directly to $z$. Otherwise use
$T_m=\mathbf D^m z$. In (5) the solved time rows of $q,z$ have
the same matrix $\mathsf A^i(q)$ of eq:sm-solved. The curvature
factors give at least two differentiated slopes. Strip the
$H^\delta,X_\delta$ multiplier $C(q)$ as in L40-01 §2.
Write $H_k^a(v)=\sum_{l\le k}2^{-a(k-l)}v_l$. Repeating (6)
there with the first mixed norm test above gives
$$
 \|\mathscr D T_m\|_{H^\delta}\lesssim_b
 \sum_k\left[M_b\mu_k^{1-2\sigma}H_k^{1-\sigma}(x)^2+
 E_b H_k^{1-\sigma}(x)H_k^\sigma(Z_\cdot)\right]
 \lesssim_b B^2 M_b+E_b BZ .                                       \tag{3}
$$
For $z$ highest leave one derivative on each of two slopes.
For $q$ highest leave one on a second slope. Move every
remaining power to $k$, summing extra slopes by
$\sum_l\|P_l q\|_\infty\lesssim E$. This pays all outputs
through $k+O_m(1)$.

In converting $T_m$ back to coordinate derivatives the lower
products have total order $m$ and at least one differentiated
slope. With $z$ highest the lower derivative sum costs
$C\mu_k^{3/4}E$, leaving $C_b\sqrt{1+k}\mu_k^{-1/8}E
\|z\|_{X_{b-1/8}}$ after summing possible outputs. With $q$
highest the crude $\sqrt{1+k}$ loss would remain at $\delta=0$.
At output $i\le k+O_m(1)$ keep the $z_l$ input in $L^\infty$
or use $L^1\to L^2$ Bernstein after pairing it with $q_k$ in
$L^2\times L^2$. With all derivatives moved to $k$ the coefficient
on $\mu_k^{b+1}\sup_K\|P_kq\|_2\sqrt{\mu_l}\sup_K\|P_l z\|_2$
is at most
$$
 C_b(\mu_i/\mu_k)^\delta\mu_k^{-1}
       \min(\mu_l,\mu_i^{3/2}\mu_l^{-1/2})
 \le C_b(\mu_i/\mu_k)^{1+\delta}.
$$
This includes $i=0$. In fact the minimum is bounded by
$\mu_i 2^{-|i-l|/2}$. Sum $l$ in $\ell^1$ and convolve in $k$
to obtain $C_b E_b\|z\|_{Y[K]}$. Apply the same bounds at launch.
All-spatial derivative slots have leading coefficient one.
Invert on annuli, use (2) on the ball and interpolate
$X_{b-1/8}$ between $X_b$ and $X_{1/2}\le Y[K]$ to absorb
the lower term up to $C_b\|z\|_{Y[K]}$. Use L40-01 (2),
(3) above and Gronwall on prefixes with coefficient $C_b B^2$.
Integrating homogeneous impulses as for (2) avoids differentiating
the forcing. Since $H^b\subset Y$, this gives
$$
 \|dy\|_{X_b(K)}\lesssim_b J_{H^b}+E_b J_Y .                        \tag{4}
$$

## 3. Normal pairing, conversion and commutation

Use the $L^6$ height representative. For the upward normal
$\nu=a_q(-m^{-1}P,1)$, use $\nu_j$ at $\mathsf S_jq$,
$f_j=\nu-\nu_j$, $c'_j=-f_j\cdot f_j/2=\nu\cdot\nu_j-1$
with the signed ambient pairing. Write
$\mathcal P=1+\sum c'_jP_j$ and solve $\mathcal P y=a_qv$
by the smooth inversion of L39 §4. With
$V=(H^{00})^{-1}\Theta_{\alpha\eta}\Theta^{\alpha\eta}$,
$\Theta=a_q\partial q$, use $(D+V)\nu=0$ and
$D(\nu_j\cdot\nu_j)=0$. Then
$$
 \begin{aligned}
 \mathcal B_j&=(D+V)(1+c'_j)
  = f_j\cdot D\nu_j+A^{\alpha\eta}
   (2\partial_\alpha\nu-\partial_\alpha\nu_j)\cdot\partial_\eta\nu_j,\\
 \mathcal P Dy&=(H^{00})^{-1} L_qv-\mathcal R,\qquad
 \mathcal R=\sum_j(c'_j[D,P_j]y+\mathcal B_jP_jy+
             2 A^{\alpha\eta}\partial_\alpha c'_j P_j z_\eta).
 \end{aligned}                                                      \tag{5}
$$
This uses $\sum[D,P_j]=0$ and L39 eq:st-jacobi. The vertical
momentum $-a_qH^{0\eta}\partial_\eta v$ enters before projection.

On paths or faces write $|\cdot|_d$ for $X_d,H^d$ and
$|\cdot|_Y$ for their $\ell^1$ half-order counterpart. Set
$s_0=13/8$. Use
$$
 |Cg|_Y\lesssim |C|_{s_0}|g|_Y,\qquad
 |Cg|_b\lesssim_b |C|_{s_0}|g|_b+|C|_{b+1}|g|_Y                     \tag{6}
$$
with constants counted only at $s_0$. The lower $g$ through
$l$ costs $C\mu_l|g|_Y$ in supremum. This leaves
$\mu_l^{-1/8}$ at the lower order. Sum outputs $i\le l+C$
with $2^{a(i-l)}$ at $a=1/2,b$. For the coefficient bounds use
[L40-03c](L40-03c-normal.md) §2, including its composition
proof with more than $b+1$ spatial derivatives. In particular
$$
 |f_j|_{s_0}\lesssim E\lambda^{-1/8},\quad
 |f_j|_{b+1}+\lambda|f_j|_b+|df_j|_b\lesssim_b E_b,\quad
 |dc'_j|_\gamma\lesssim E^2,\quad |dc'_j|_b\lesssim_b E E_b .
$$
Since $\|f_j\|_\infty\lesssim E\lambda^{-1/4}$, the two
coefficient norms of $c'_j$ in (6) cost
$CE^2\lambda^{-3/8}$ and $C_b E E_b\lambda^{-1/4}$.
For $dc'_j P_j y$ above coefficient index $j$ use $|dc'_j|_b$
or $|dc'_j|_\gamma$ (since $X_\gamma\subset Y[K]$) and
$\|P_j y\|_\infty\lesssim\sqrt\lambda\|P_j z\|_2$ on annuli.
Sum using $\ell^1$. Through $j$ its supremum costs
$CE^2\lambda^{3/4}$ and annular inversion gains $\lambda^{-1}$.
The ball height costs $C\|z\|_2$ in supremum by $L^6$.
The same split applies to $d(a_q^{\pm1})P_j v$ with $E,E_b$.
Thus $\mathcal P-1$ and its differentiated change cost $O(E^2)$
at order $Y$. At $b$ absorb the summable tails multiplying the
high input beyond a fixed $j_b$ using $E\le1$. The finite
remainder costs $C_b E_b$ times the low norm since $E\le E_b$.
Consequently
$$
 \begin{gathered}
 |g|_Y\lesssim|\mathcal Pg|_Y,\quad |dy|_Y\simeq|dv|_Y,\quad
 |g|_b\lesssim_b|\mathcal Pg|_b+E_b|g|_Y,\\
 |dy|_b\lesssim_b|dv|_b+E_b|dv|_Y,\quad
 |dv|_b\lesssim_b|dy|_b+E_b|dy|_Y .
 \end{gathered}                                                      \tag{7}
$$

On a slice put $B_j=\sum_i2^{-|i-j|/16}x_i$,
$\widehat B_j=B_j+\lambda^{-1/8}B$, so $\|\widehat B\|_2\lesssim B$.
L39 eq:st-coeff now costs $\mu_l^{3/8}B_l$ for the differentiated
rows, including truncated ones, and $\mu_l^{-5/8}B_l$ for smooth
coefficients on annuli. Indeed the spatial difference at kernel
scale costs $\mu_l^{-\sigma} B_l$ after averaging, paired with
the kernel $L^{3/2}$ factor $\mu_l$ and $\|\partial q\|_3\lesssim E$.
Apply first in the solved time row, then to the products.
For $R_j=P_j,\mathsf S_j$ I get
$$
 \begin{aligned}
 \|[D,R_j]y\|_Y&\lesssim \lambda^{3/8}(BM+EZ),\\
 \|[D,R_j]y\|_{H^b}&\lesssim_b
              \lambda^{3/8} B M_b+\lambda^{5/8}E_b Z .              \tag{8}
 \end{aligned}
$$
Since $A^{00}=1$ only $[A,R_j]\partial_i z$ occurs. Through
coefficient index $j-6$ only comparable $z$ survives. The
kernel moment cancels its derivative at cost $\lambda^{3/8}B$.
For coefficient indices $j-5$ through $j+4$ use
$\|\partial_x\mathsf S_{j+9}z\|_\infty\lesssim\lambda^{1+\sigma}Z$
and coefficient $L^2$ costs $E\lambda^{-r}, E_b\lambda^{-b-1}$
after removing constants. For $l>j+4$ outside the projection
the weighted coefficient sums cost $E\lambda^{-5/4}, E_b/\lambda$.
Inside, comparable inputs returning low cost, for $a=1/2,b$,
$C_b\lambda^a B\|z\|_{H^a}\sum_{l>j+4}\mu_l^{3/8-a}$.
The output through $j+C$ costs only $C\lambda^{1/2}$ from
$L^2$ to $Y$, including zero. These powers give (8).

## 4. Summing the forcing

For $a=\gamma,b$ the revised coefficient bounds are
$$
 \|\mathcal B_j\|_{H^a}\lesssim_a E_a\lambda^{3/8}\widehat B_j,
 \qquad \|dc'_j\|_{H^a}\lesssim_a E_a\lambda^{-5/8}\widehat B_j .
                                                                    \tag{9}
$$
For $y=q_\eta$ in the high estimate of (8) the differentiated
lower sum costs $\lambda^{1+3/8} B$, giving
$C_a E_a\lambda^{3/8}B$ for the commutator. In
$\mathsf S_j Dq_\eta=-\mathsf S_j((\partial_\eta A)\partial q)$
use this same return sum above $j+5$ and the lower supremum
$C\lambda^{3/8}B$ otherwise. The chain rule on $\nu_j$ adds
two truncated derivatives at this cost. Thus
$\|D\nu_j\|_{H^a}\lesssim_a E_a\lambda^{3/8}B$.
Use L40-03c (A) on $f_j D\nu_j$ with
$|f_j|_{b+3/4}\lesssim_b E_b\lambda^{-1/4}$, giving at least
$\lambda^{-1/8}$ gain. In the other products one derivative
is truncated. Through $j+5$ both derivative suprema cost
$C\lambda^{3/8} B_j$ and above this only the other factor
can stay high, attaching the smooth coefficients to it.
For $dc'_j=-f_j\cdot df_j$ use
$\|f_j\|_\infty\lesssim\lambda^{-5/8} B_j$ and
$|f_j|_a\lesssim_a E_a/\lambda$ against $df_j$ through $j+5$.
Above it the lower $f_j$ through $l-5$ preserves annular output
for $P_l df_j$. Group the rest by $f_j$ index $k\ge l-4$,
at cost $C_a E_a\sum_{k\ge j+2}\mu_k^{-5/8}B_k
\lesssim_a E_a\lambda^{-5/8}B_j$. This proves (9).

The integrated coefficient norms of $c'_j$ in (6) on a slice
cost $CE\lambda^{-3/4}B_j$ and $C_b E_b\lambda^{-5/8}B_j$
by the improved supremum. Against (8) the gains are at least
$\lambda^{-1/8}$ and $\lambda^{-1/4}$. For the other terms in
(5) keep the outside $A$ for last. The low coefficients through
$j$ cost $\lambda B^2,B^2$ in supremum by L39 eq:st-split.
On annuli sum $CB^2\|P_jz\|_2$ with the output kernels of (6).
Above $j$ multiply (9) by $\lambda^{-3/8}Z_j,\lambda^{5/8}Z_j$
respectively, expanding the coefficient first and using the
same output kernels. At the lower order use $H^\gamma\subset Y$.
Sum $\sum_j\widehat B_j Z_j\lesssim BZ$. The ball height
adds $C_a E_a B M$. Restoring $A$ by (6) gives
$$
 \|\mathcal R\|_Y\lesssim B^2M+EB(M+Z),\qquad
 \|\mathcal R\|_{H^b}\lesssim_b B^2M_b+
                      E_b((B+B^2)M+BZ).
$$
Apply (6) to $(H^{00})^{-1}$ and (7) to $g=Dy$. In (2)
absorb $C(\|B\|_2^2+E\|B\|_2)$ at the fixed lower reserve,
giving $J_Y+\|dy\|_{Y[K]}+\|Z\|_{L^2_K}\lesssim F_Y$.
On each prefix $K'$ the high forcing now costs
$$
 \|Dy\|_{L^1_{K'}H^b}\lesssim_b
 F_{H^b}+E_b F_Y+\int_{K'} B^2 M_b\,dt .
$$
Use (7) at zero, (4) and Gronwall, then (7) on paths.
This proves (1).

## 5. Differences and physical return

On a fixed smooth compatible segment L40-01c §5 and L40-03c
§4 give the differentiated flux remainder $O_{\rm pair}(\eta^2)$
in $L^1 H^b$, hence in $L^1Y$, for mesh $\eta$. Both terms
vanish after summing since the high size is bounded by the sum
of the endpoint sizes. Pass via L31 on finite lists, increasing
to the full norms. Thus both lines of (1) hold for differences
with zero forcing and the sum of the two high trace sizes.

Under the physical hypotheses of L40 on the original L39
interval $J$, now using $M$ for the bound $\|G^i\|_{H^r}\le M$,
I get
$$
 \begin{aligned}
 \|d_XW\|_{Y[J]}&\lesssim_{M,q_0}\|D_*\|_Y,\\
 \|d_XW\|_{X_b(J)}&\lesssim_{M,q_0,A}\|D_*\|_{H^b}+M_A\|D_*\|_Y,\\
 \|W\|_{X_A(J)}&\lesssim_{M,q_0,A}\|P_0 W(0)\|_2+\|d_XW\|_{X_b(J)} .
 \end{aligned}
$$
The ball datum is used only for the height. In L40-01d (2)
apply the analysis kernel at $a=1/2$ in $\ell^1$ after
the group square norm. Minkowski gives
$\|(\|E^1_{D'}-E^0_{D'}\|_Y)_{D'}\|_2\lesssim_{M,q_0}\|D_*\|_Y$.
For high synthesis use this and the individual square sums at
$A$ exactly as there. For $Y[J]$ synthesis bound
$\ell^1_j\ell^2_{D'}$ by $\sqrt{N_*}\ell^2_{D'}\ell^1_j$
with L39 eq:st-number. The centered cutoffs, full affine
time row, density and cone comparison are unchanged. Large
separation uses the lower bound on $\|D_*\|_2$ and the L35
individual estimates. If the reserve shortens the first patch,
iterate on the bounded number of lower-size pieces of L40-01d
using the first bound here for restarted $Y$ and L35 for the
individual high sizes. Recover the height as in L40-01d.

One step lost on replacing $Y$ by $H^{1/2}$ is the absolute
sum of $\|P_j y\|_\infty$ in (7). Its displayed
majorant would cost $\sqrt{N}$ on $N$ equally weighted bands.
This is only a limit of the calculation.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1) | 106394EE7625 |
| [Conventions](../notes/notation.md) | Chart, blocks | F19C3033D2F3 |
| [Tensor propagation](L40-01-energy.md) | (2), (5), calculation (6) | 63B6986F62A9 |
| [Normal change](L40-01c-normal.md) | (2), §5 | 9E1BE6B2BC7A |
| [Physical return](L40-01d-physical.md) | (2), chart and restart | 6EB3A342C2C1 |
| [Normal review](L40-03c-normal.md) | §2 (A), §4 | BC4BEDD100F4 |
| [Angular integral](../tex/dispersion.tex) | eq:disp-phase, eq:disp-kernel, eq:disp-set | DB6E57711D97 |
| [Transfer](../tex/transfer.tex) | eq:trf-goal, Lemmas 2–3 | CD946C94DD26 |
| [Counts](../tex/counting.tex) | eq:cnt-scales, eq:cnt-fixed, eq:cnt-times, Lemma 3 | 4B6C648D4DDB |
| [Construction](../tex/construction.tex) | eq:sm-solved, Lemma 4 | CF0679C22C1B |
| [Comparison](../tex/comparison.tex) | eq:cmp-solved, eq:cmp-source | 55FF8359763C |
| [Completion](../tex/completion.tex) | eq:lim-regularity, Lemma 1 | 7E3A111AEA50 |
| [Cones](../tex/local.tex) | Lemma 7 | 3336B178A42D |
| [Flow](../tex/flow.tex) | eq:fl-flow | 7D2DE3FFE08C |
| [Stability](../tex/stability.tex) | eq:st-count, eq:st-coeff, eq:st-jacobi, eq:st-split, §§4–6 | 8EB95FB7CF9D |
