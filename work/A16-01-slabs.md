# A16-01 · Projected one-forms and the normal wave

22 December 2026 · [Charts](A16-01-charts.md) · [Result](A16-01.md)

Assume (C1)–(C6) and fix $1/2\le\sigma<\sigma_*=(1+\sqrt{17})/8$.
Write $\alpha=(1-\sigma)/(1+\sigma)$. For every closed
subinterval $K\subset I$ and each physical spatial output $k\ge0$ we claim
$$
 \boxed{\begin{aligned}
 \|P_k G\|_{L^3_K L^6_x}&\lesssim_\sigma
                  2^{(2/3+\alpha/3)k}\mathcal E_K(G),\\
 \|P_k G\|_{L^2_K L^\infty_x}&\lesssim_\sigma
           \sqrt{1+k}\,2^{(1+\alpha/2)k}\mathcal E_K(G).
 \end{aligned}} \tag{S1}
$$
Here $G$ is a one-form as in [C2](A16-01-charts.md), and
$P_k=S_k-S_{k-1}$ with $S_{-1}=0$,
$S_k=\rho(2^{-k}D_x)$ as in [A15](A15-01.md).
Use the inhomogeneous spatial cutoffs separately in each
coordinate system. There is no spectral assumption on $G$.

## Normalized interval and return

First intersect $K$ with one piece of length $r$ in (C3)
and call the intersection $K_0$. Ignore singleton pieces in
the time integrals. Fix a cell and normalized output
$\lambda=2^j\ge2$. In the normalized time range $K'$ of
$K_0$ use the additive partition of [A5 (S2)](A5-01-slabs.md)
by the measure $(1+B_\sigma^2)d\tau'$. Take successive
intervals of mass $\delta\lambda^{-\alpha}$ with a possible
smaller last interval. The count satisfies
$$
 m_j=\left\lceil\delta^{-1}\lambda^\alpha
         (|K'|+X_{\sigma,K'})\right\rceil
           \lesssim_\sigma \lambda^\alpha. \tag{S2}
$$
Use closed intervals with disjoint interiors. This controls
arbitrarily many separated bursts by their total mass.

By (C4) each slab meets [A4 (W1)–(W2)](A4-01-oneform.md) for
the small normalized metric $\mathbf g'_i$ with the same fixed
output profile and $\delta$. We use the one-form estimate of
that calculation including its two temporal signs. Its optical
background cutoff has scale $M\simeq\lambda^{1/(1+\sigma)}$
and the length and mass budgets are both
$\delta\lambda^{-\alpha}$. At the maximal length the angular
scale $(\lambda\lambda^{-\alpha})^{-1/2}$ and transverse
scale $(\lambda^{-\alpha}/\lambda)^{1/2}$ give the corresponding
paraxial scales up to fixed constants. No angular localization
is imposed on the form. The estimate includes the comparison
operator and absorption on the full metric in those coordinates.

The energy of $V_i$ on each slab is bounded by $E_i$ from (C6).
Cube the $L^3L^6$ estimate and square the $L^2 L^\infty$ estimate,
then add the integrals. The costs for $P_j^{y'}V_i$ are bounded by
$$
 C\lambda^{2/3} m_j^{1/3} E_i,\qquad
 C\lambda \sqrt{m_j\log(1+\lambda)} E_i
 \tag{S3}
$$
respectively. For $j=0$ use Bernstein directly on the
normalized time piece of length at most one.
With $(p,v)$ equal to $(3,6)$ or $(2,\infty)$ in norm
subscripts, the return bound of A5 (C4) reads
$$
 \|P_j^y U_i\|_{L_\tau^p L_y^v}
 \lesssim \|C_{p_i}\|n_{p_i}^{-1/p}d_{p_i}^{-1/v}
   \sum_{|l-j|\le M_0}\|P_l^{y'} V_i\|_{L_{\tau'}^p L_{y'}^v}.
$$
Indeed the shear is a translation on each slice and
$|\xi|/d_{p_i}\le |D_{p_i}^{-T}\xi|\le|\xi|$. Thus
$M_0=2+\lceil\log_2\sqrt{1+A_1^2}\rceil$ suffices including
both balls. The exterior projection has bounded kernel mass.
This uses the covector matrix, including the time slot.

## Global spatial projection

For these two norm pairs let $(a,L_j)$ denote respectively
$(2/3+\alpha/3,1)$ and $(1+\alpha/2,\sqrt{1+j})$. By
(C6), (S2) and (S3),
$$
 \left(\sum_i\|P_j^y U_i\|_{L_\tau^p L_y^v}^2\right)^{1/2}
      \lesssim_\sigma L_j 2^{aj}r^{-3/2}\mathcal E_{K_0}(G).
$$
Reconstruct $G$ on $K_0$ by $\mathcal T_r(U_i)$ with $\kappa$
from (C5), since $\eta=1$ there. Extend by zero in time
within the unit piece for this spatial estimate, reflecting
the time variable in the integral on the negative half.
Apply [A12 (S1)](A12-01-synthesis.md) at lattice exponent two.
Put $m=k-J$, $m_\pm=\max(\pm m,0)$, $\gamma=3(1/2-1/v)$.
For an integer $D>a+1$ this gives
$$
 \begin{aligned}
 \|P_k^x G\|_{L^p_{K_0} L^v_x}
 &\lesssim_\sigma r^{1/p-\gamma}2^{-\gamma m_-}
  \sum_{j\ge0}2^{-D|m_+-j|}L_j2^{aj}\mathcal E_{K_0}(G)\\
 &\lesssim_\sigma r^{1/p-\gamma}2^{-\gamma m_-}
                       L_{m_+}2^{a m_+}\mathcal E_{K_0}(G)\\
 &\le C_\sigma r^{\alpha/p} L_k 2^{ak}\mathcal E_{K_0}(G).
 \end{aligned} \tag{S4}
$$
The last step uses $a<\gamma$ and $1/p-\gamma+a=\alpha/p$.
All spatial cutoff leakage, including $k<J$, enters the first
line. The series represents the physical projection by absolute
convergence in this norm and distributional synthesis. One can
first truncate the cells and input blocks. Cell tails vanish
by (C6), and the displayed summable kernel controls input tails.
The $p$th powers add across at most $2R/r$ pieces, giving
(S1) with factor at most $C_\sigma(2R/r)^{1/p}r^{\alpha/p}$.
The radius is fixed by (C1), independently of the frequency.
For a singleton $K$ the left sides vanish.

## The requested normal variation

Let $w=Q^{-1/2}z$ with smooth Sobolev wave data at $t_0\in K$.
By [A14 (V2)](A14-01-variation.md) and [A15 (L5)](A15-01-linear.md),
$$
 \begin{aligned}
 \mathcal L^\phi z=0&\quad\Longrightarrow\quad
  \mathcal L_{\mathbf g}(dw)=(-\mathcal V w,0),
        \qquad\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta},\\
 \mathcal E_K(dw)&\lesssim \|dw(t_0)\|_2 .
 \end{aligned} \tag{S5}
$$
Indeed the source costs
$C|K|^{1/3}\|\Theta\|_{L^3_K L^6}^2\sup_K\|\partial_xw\|_2$
using $\|w\|_6\lesssim\|\partial_x w\|_2$.
The signed contraction is bounded in absolute value using (C1).
Use $\sigma=11/18$ so $\alpha=7/29$. For $k\ge1$, insert a
smooth enlarged annular cutoff in the spatial inverse gradient.
Its kernels have $L^1$ norm $O(2^{-k})$. Thus
$$
 \|P_k w\|_{L^3_K L^{10}}
 \lesssim 2^{(1/5-1)k}\|P_k \partial_x w\|_{L^3_K L^6}
 \lesssim 2^{-23k/435}\|dw(t_0)\|_2 . \tag{S6}
$$
Here $3(1/6-1/10)=1/5$ and $2/3+7/87=65/87$.
For $P_0 w$ use its $L^6$ bound and Bernstein, at cost
$C|K|^{1/3}\|dw(t_0)\|_2$. Absolute summation proves (A16),
with no zero-order height norm. More generally for $6\le v\le\infty$,
$$
 \sum_{k\ge0}\|P_k w\|_{L^3_K L^v}
       \lesssim_{\sigma,v}\|dw(t_0)\|_2
 \quad\text{if}\quad 3(1/6-1/v)<(1-\alpha)/3 . \tag{S7}
$$
For fixed $\sigma$ the equality in (S7) gives a constant
block bound at this choice of slab length. Taking
$\sigma'=(\sigma+\sigma_*)/2$ restores a strict gain.
The union is $6\le v<9(7+\sqrt{17})/8$, since
$\alpha_*=(5-\sqrt{17})/4$. The limiting exponent is not
covered by the summation. By approximation
(S5)–(S7) also hold for the continuous energy solution of A15
on the fixed smooth graph. Indeed its gradients and heights
converge in $C_K L^2$ and $C_K L^6$ respectively in the normal
variable by (L5), and the estimates on differences give the
same limit in the stated spacetime norms.
