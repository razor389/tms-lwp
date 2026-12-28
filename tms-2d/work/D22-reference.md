# D22g · Comparison with one smoother datum

23 December 2026 · [Summation](D19-summation.md) · [Dependence](D19-dependence.md) · [Assembly](D22-assembly.md)

## 1. Pointwise regularity of the solution map

Let $s\ge7/3$, $0<\rho\le1$ and $s+\rho\ge17/6$.
For any physical datum $D\in\mathcal H^{s+\rho}$ as in
D22a and all sufficiently close $\widetilde D\in\mathcal H^s$
the ordinary pairs on the fixed interval satisfy
$$
 \sup_{I_R}\|\widetilde\phi[t]-\phi[t]\|_{\mathcal H^s}
             \le C\|\widetilde D-D\|_{\mathcal H^s}^{\alpha}.
 \tag{1}
$$
Take $\alpha=\rho$ for $s+\rho>17/6$ and any $0<\alpha<\rho$
for $s+\rho=17/6$. The constant may depend on
$s,\rho,\alpha,A,q_*,R$ and $\|D\|_{\mathcal H^{s+\rho}}$.
In particular **one derivative on the reference datum
suffices for pointwise Lipschitz continuity** for every
$s\ge7/3$. For smaller positive gains with $s+\rho<17/6$,
D19f (6) gives the weaker exponent $\rho/(\rho+s-5/6)$
by the same localization as in §6 below.

Here is the estimate on a plane in the family of D21b.
Use admissible perturbation data $X,Y$ with
$$
 \eta=\|X-Y\|_{\mathcal H^s},\qquad
 B=\|Y\|_{\mathcal H^{s+\rho}}+\eta\le L .
$$
After one uniform reduction of the lowest threshold
to accommodate cutoffs, we will prove
$$
 \sup_{|t|\le1}\|\mathcal P_t^p X-\mathcal P_t^p Y\|_{\mathcal H^s}
           \lesssim_L B^{1-\alpha}\eta^\alpha .
 \tag{2}
$$
At $\alpha=1$ use $\eta$ on the right. Constants may
also depend on the orders and the compact plane family.
Take $\eta>0$ by uniqueness. Write $a=s-1$ for the top
slope order and $r=a+\rho-1$ for the lower slope order.

## 2. Controlling the discarded outputs

Pass at zero to normalized data $\widehat X,\widehat Y$
by D21b (2). The hats here denote a change of variables.
Take an integer $N\ge0$ with $B/\eta\le2^N<2B/\eta$.
Define $X_N,Y_N$ by returning $S_N\widehat X,S_N\widehat Y$
to physical variables. All cutoffs are admissible by
the uniform norm bounds at slope order $4/3$. We have
$$
\begin{aligned}
 \|X_N-Y_N\|_{\mathcal H^s}&\lesssim\eta ,\\
 \|X_N\|_{\mathcal H^{s+\rho}}+\|Y_N\|_{\mathcal H^{s+\rho}}
    &\lesssim B ,\\
 \|X_N\|_{\mathcal H^{s+1}}+\|Y_N\|_{\mathcal H^{s+1}}
    &\lesssim B\,2^{(1-\rho)N}.
\end{aligned} \tag{3}
$$
Indeed the second line costs $C(B+2^{\rho N}\eta)$.
Use one more frequency weight for the third.

Choose any integer $m$ with $d=m+1-s\ge2$. For
$c_l(Z)=\|P_l Z\|_{\mathcal H^s}$ put
$$
 T_N(Z)=\sum_{l=0}^N2^{-d(N-l)}c_l(Z)
                +\left(\sum_{l>N}c_l(Z)^2\right)^{1/2}.
$$
By D19d (3), §§3–4 the supremum of the trace error of
each solution relative to its own truncated solution
costs at most $C T_N$ of its normalized datum. Indeed
the normalized estimate controls the ordinary pair.
Use $n_p\le1$ and D21b (2) on each slice. For the
truncated solution D19d identifies the smooth flow.
Thus the combined error costs
$$
 T_N(\widehat X)+T_N(\widehat Y)
             \lesssim \eta + B\,2^{-\rho N}. \tag{4}
$$
Use Cauchy–Schwarz on the difference. For the reference
use $c_l(\widehat Y)\lesssim B2^{-\rho l}$ and $d>\rho$.
Formula (4) uses the tail estimate for successive
truncations of a single datum. A uniform top comparison
for two smooth approximations is not assumed.

## 3. The smooth difference in the normalized chart

For the two truncated solutions work until §6 in the
same normalized coordinates. Write $q=dF,\ \widetilde q=d\widetilde F$
for the slopes of the perturbations, $w=F-\widetilde F$,
$v=dw$ and $E_b(t)=\|v(t)\|_{H^b}$. Use
$$
 \sigma=\begin{cases}r,&r>5/6,\\
                   r+1/(N+4),&r=5/6,\end{cases}
 \qquad D_\sigma=1+(\sigma-5/6)^{-1/2}.
$$
In either case $r\le\sigma\le a$. In the second case
$\rho\le1/2$. From (3), the cutoff support and D19a (3),
$$
 \|(q,\widetilde q)\|_{\mathcal Z^{1+\sigma}}\lesssim B,\qquad
 \sup E_{r+1}\lesssim B,\qquad E_\sigma(0)\lesssim\eta .
$$
Indeed the extra frequency cost $2^{N(\sigma-r)}$ is
at most two. At variable order interpolate the two
estimates at fixed orders $r+1,r+2$ for the slopes
using Hölder on the weighted block sums. The second costs
$C2^N B$. The argument applies to the differentiated
slopes at orders $r,r+1$ as well. Thus with
$K(t)=\|(\partial q,\partial\widetilde q)(t)\|_\infty$,
$$
       \|K\|_{L^4([-1,1])}\lesssim_L D_\sigma .
$$
Sum on each half by Cauchy–Schwarz with
$2^{-k(\sigma-5/6)}$ and D19a (2)–(3).

Let $A^i$ denote the first row of D14a (4), so
$F_{tt}=A^i(q)\partial_i q$. For $G_k=dP_k w$ we get
$dG_k=0$ and, on the first graph,
$$
\begin{aligned}
 f_k=\mathbf D^\alpha (G_k)_\alpha
 &= H_q^{00}\big([P_k,A^i(q)]\partial_i v
                         +P_k(C^i\partial_i\widetilde q)\big),\\
 C^i&=A^i(q)-A^i(\widetilde q) .
\end{aligned} \tag{5}
$$
This uses harmonicity and $P_k$ on spatial variables
alone. The inverse metric entry multiplies the result
outside the projection. The two solutions are smooth
and the coefficients stay in the small ball of D14a.

## 4. A dyadic bound for the source

We claim, at each time,
$$
 \left(\sum_{k\ge0}2^{2\sigma k}\|f_k\|_2^2\right)^{1/2}
       \lesssim_L K E_\sigma+\|v\|_\infty . \tag{6}
$$
Write $A_*=A(q)-A(0)$. Then
$\|A_*\|_{H^{1+\sigma}}\lesssim_L1$ and
$\|C\|_{H^\sigma}\lesssim_L E_\sigma$.
Indeed the composition argument of D19e §§1–2 needs
only smooth functions of the slopes here. Telescope
at $S_j(q,\widetilde q)$. Each increment is a bounded
matrix times the $j$th block, with matrix derivatives of
order $m$ bounded by $C_m2^{mj}$ by Bernstein. Thus the
$L^2$ cost from $j$ to $k$ is $\lesssim_m\min(1,2^{-m(k-j)})$.
Weight and sum with $m>1+\sigma$. Apply this also to
the averaged derivative in $C$ after removing its constant.
Multiplication by $H^{1+\sigma}$ acts on $H^\sigma$ by
interpolation as in D22a (5) between $L^2$ and the
$H^{1+\sigma}$ algebra bound. The latter follows by
Fourier convolution and $\|\widehat u\|_1\lesssim\|u\|_{H^{1+\sigma}}$.
All bounds are uniform in the indicated $\sigma$ for fixed $s,\rho$.

For the commutator put $v_j=P_jv$. The term
$[P_k,S_{j-4}A_*]\partial_i v_j$ vanishes unless
$|k-j|\le4$. Take negative cutoffs to be zero. The
first moment of the kernel gives $C2^{j-k}K\|v_j\|_2$.
The rest is a sum of
$[P_k,P_l A_*]\partial_i S_{l+3}v$ with $l\ge k-6$.
Both products cost $C2^l\|P_l A_*\|_2\|v\|_\infty$.
The weighted kernel $2^{-\sigma(l-k)}$ on this range
is summable, including the ball.

Likewise for $P_k(C^i\partial_i\widetilde q)$ put the
low factor in $L^\infty$ and the other block in $L^2$.
Specifically sum $S_{j-4}C^i\,P_j\partial_i\widetilde q$
and $P_l C^i\, S_{l+3}\partial_i\widetilde q$ in the same
ranges. This costs $C_L\|v\|_\infty+C K\|C\|_{H^\sigma}$.
The factor $H_q^{00}$ is bounded. This proves (6).

## 5. Energy and the fourth norm

Take $J$ of length $0<h\le1$ with initial face $t_0$
in either orientation. Assume $\int_J K\,dt\le1$. Set
$$
 X_J^2=\sum_{k\ge0}2^{2\sigma k}
        \big(\sup_J\|G_k\|_2+\|f_k\|_{L^1_J L^2}\big)^2.
$$
The energy of $P_k w$ on the first graph and (6) give
$$
 X_J\lesssim_L E_\sigma(t_0)+
           \int_J(K E_\sigma+\|v\|_\infty)\,dt . \tag{7}
$$
Indeed use the stress tensor of D21a (4) in normalized
coordinates, with normal $T$ and $d\mu_g$. The energy
is comparable to $\|G_k\|_2^2$ and the lapse is bounded.
The deformation of $T$ costs $C K$, since the metric
and $T$ are smooth in $q$. The spatial cutoff error at
radius $H$ costs $C H^{-1}\int_J\|G_k\|_2^2\,dt$.
Take the square root, regularizing at zero, apply Gronwall
and then Minkowski. In particular $\sup_J E_\sigma\lesssim X_J$.

For $\lambda=2^k\ge2$ apply D10a (1)–(2) to $G_k$
with a fixed annular symbol equal to one on the support
of the block at unit scale. The exact first graph is
small in $H^{4/3}$ by D19a. Its D10a budget density satisfies
$$
 \sum_j2^j\|P_jq(t)\|_\infty^2
           \lesssim\|q(t)\|_{H^{3/2}}^2\lesssim_L1.
$$
Thus $C_L(1+h\lambda^{1/3})$ intervals suffice. On each
the source is the full $f_k$, with zero curl. Sum fourth
powers using $\lambda^{3/4}$ per interval. This gives
$$
 \|G_k\|_{L^4_JL^\infty}
 \lesssim_L \lambda^{5/6}(\lambda^{-1/12}+h^{1/4})
       \big(\sup_J\|G_k\|_2+\|f_k\|_{L^1_J L^2}\big).
$$
Use Bernstein for the ball and Cauchy–Schwarz to sum.
The first weight has a uniform gap $1/12$. Hence
$$
          \|v\|_{L^4_J L^\infty}\lesssim_L
                        (1+h^{1/4}D_\sigma)X_J . \tag{8}
$$

## 6. Iteration and return to physical data

By (7)–(8) the coefficient to absorb is bounded by
$$
 C_L\left(\int_J K\,dt + h^{3/4}+hD_\sigma\right).
$$
Divide each half at successive masses $c_L$ of
$(K+D_\sigma)\,dt$, allowing a shorter final piece.
Choose $0<c_L<1$ so the last display is at most $1/2$.
There are at most $C_L D_\sigma$ pieces by §3. Thus
$X_J\lesssim_L E_\sigma(t_0)$ on each, and iteration
in either direction gives
$$
       \sup E_r\le\sup E_\sigma
             \lesssim_L \exp(C_L D_\sigma)\eta .
$$
Since $a=\rho r+(1-\rho)(r+1)$, interpolate with
$\sup E_{r+1}\lesssim B$ to get
$$
 \sup E_a\lesssim_L
           \exp(C_L D_\sigma) B^{1-\rho}\eta^\rho .
$$
Recover the low height by integration. Return the
ordinary pair by D21b (2) and add (4). For $r>5/6$
the exponential depends only on the allowed constants.
At $r=5/6$ we have $D_\sigma=1+\sqrt{N+4}$. For
$0<\alpha<\rho$ the exponential is bounded by
$C_{L,\alpha}2^{(\rho-\alpha)N}$, proving (2). We
have no estimate at $\alpha=\rho$ in this case.

For (1) freeze both the planes and the means of D22b §4
at $D$. The perturbation differences are exactly the
cutoff data differences. Thus $\sum_i\eta_i^2$ costs
$C_{s,R}\|\widetilde D-D\|_{\mathcal H^s}^2$ by D22a (5),
and $\sum_i B_i^2$ is bounded by D22a (4). All cells
are admissible for sufficiently close data. Apply (2)
and Hölder to the squared norms with weights $1-\alpha,\alpha$,
using only the difference sum if $\alpha=1$. Synthesis
by D22a (5) and fixed dilation give (1).

## 7. One fixed datum testing all larger exponents

Let $0\le\rho<1$ and $s\ge7/3$. There is an arbitrarily
small fixed $D\in\mathcal H^{s+\rho}$ at which the height
map into $H^s$ admits no pointwise Hölder bound of order
$\alpha>\rho$. This includes the failure of a Lipschitz
bound for every smaller gain than one.

Take $c_j=\epsilon 2^{-j}$, $\lambda_j=2^{j^2}$,
$a_j=c_j\lambda_j^{1-s-\rho}$ for $j\ge1$.
In translated coordinates use the exact waves of D19f §4,
$$
 c_j t+\frac{a_j}{\lambda_j}
   \sin(\lambda_j(x^1-v(c_j)t)),\qquad v(c)=\sqrt{1-c^2}.
$$
Cut off both initial entries by a fixed smooth function
supported in $B_5$ and equal to one on $B_4$. Translate
to centers separated by ten and sum. Each term costs
$O_{s,\rho}(c_j)$ in $\mathcal H^{s+\rho}$ by frequency
translation, so the series converges in this space.
Use $A=M=1$, $q_*=1/2$ for sufficiently small $\epsilon$.

Change only tilt $j$ to $c_j+\lambda_j^{-1}$, keeping
$a_j$ fixed and taking $j$ large. The initial height
is unchanged. The velocity difference costs at most
$C\lambda_j^{-1}$ in $H^{s-1}$ by the mean value theorem.
Fix $0<h<\min(R,1/2)$. D21a (2) identifies both solutions
on the translated $B_1$ at $h$. The phase change has size
comparable to $h c_j$ since $\lambda_j^{-1}=o(c_j)$.
Test against a smooth mean-one bump there times
$e^{-i\lambda_j x^1}$ in the translated coordinates.
The test costs $O_s(\lambda_j^{-s})$ in $H^{-s}$.
The constant term and reflected wave contribute
$O_K(\lambda_j^{-K})$ for every fixed $K$. Thus the
height distance is at least $c_h c_j^2\lambda_j^{-\rho}$.
Dividing by $\lambda_j^{-\alpha}$ gives divergence for
every $\alpha>\rho$.

Consequently for $s+\rho\ge17/6$ the exponent in §1 is
optimal as a supremum over guaranteed exponents.
These are statements about one smoother reference datum
in graph coordinates. They do not assert uniform top
continuity for arbitrary pairs or differentiability
of the solution map.
