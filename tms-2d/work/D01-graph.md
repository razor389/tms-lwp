# D01c · Reconstruction of the slope on smooth graphs

22 December 2026 · [Conventions](../notes/notation.md) · [One-forms](D01-forms.md)

Let $J$ be a closed interval of length at most one and let $q=dF\in C_J H^\infty$
be a solution of the normalized graph equation. Assume
$\varepsilon=\sup_J\|q\|_{H^{1+\gamma}}$ is small. For $1/3<\gamma\le3/8$
the proposed consequence of D01a–b is
$$
\begin{aligned}
 \|P_j q\|_{L^4_J L^\infty}&\lesssim_\gamma\varepsilon\,2^{-j(\gamma+1/6)},\\
 \|P_j(\partial q,\Theta)\|_{L^4_J L^\infty}
 &\lesssim_\gamma \varepsilon\,2^{j(5/6-\gamma)},\\
 \sum_{j\ge0}2^{j(1/2+\eta)}\|P_jq\|_{L^4_J L^\infty}
 &\lesssim_{\gamma,\eta}\varepsilon\qquad(0\le\eta<\gamma-1/3).
\end{aligned} \tag{1}
$$
Here $\varepsilon$ is measured on the **whole solution interval**. Replacing it by
the initial norm is a separate issue. We prove the short-interval assertion also at $\gamma=1/3$.

## 1. Translation bounds for the Codazzi system

Use the frame in D01b and the columns $w_a=\Theta(e_a,e_b)$ with $b$ fixed.
From $\mathbf D\Theta$ totally symmetric and $\operatorname{tr}_{\mathbf g}\Theta=0$,
the list $\mathcal S=\mathcal P_e w$ is the divergence and antisymmetrization of
$$
 (A(e_c))^d{}_a\Theta_{db}+(A(e_c))^d{}_b\Theta_{ad}.
$$
Equivalently $\mathcal S=\mathfrak A(q,Y)[D,\Theta]$ is bilinear in the connection variable
$D=\mathbf D Y$ and the coordinate second form, with analytic coefficients. This follows
from the Gram derivative formula of D01b §2. In particular $\|\mathcal S\|_2\lesssim\varepsilon B^2$.

For constant $h=(\tau,z)$ with $|h|\le C_0r$, $r=2^{-j}$, use
$\delta_h f(P)=f(P+h)-f(P)$. The required estimates on a subinterval $I$ are
$$
\begin{aligned}
 \sup_{t,t+\tau\in I}\|\delta_h w(t)\|_2&\lesssim\varepsilon r^\gamma,\\
 \int_{I\cap(I-\tau)}\|\delta_h\mathcal S(t)\|_2\,dt
       &\lesssim \varepsilon r^\gamma\int_I\widetilde B^2\,dt,\\
 \|\delta_{(0,z)}(\varrho\mathcal S)(t)\|_2
       &\lesssim\varepsilon r^\gamma\widetilde B(t)^2.
\end{aligned} \tag{2}
$$
Here $\widetilde B=B+\varepsilon$. The superscript in $B^*$ of D01a is unrelated.

For the first line the coordinate form $\Theta=J_1^i(q)\partial_i q$ satisfies
$\|\Theta\|_{H^\gamma}+\|\partial_t\Theta\|_{H^{\gamma-1}}\lesssim\varepsilon$.
Differentiate the solved expression, placing the derivative on $J_1^i(q)q_t$ inside
a spatial divergence. The remaining products of first derivatives lie in
$L^{1/(1-\gamma)}\subset H^{2\gamma-1}\subset H^{\gamma-1}$
by Sobolev and duality in two dimensions. Interpolate the time difference between
$H^{\gamma-1}$ and $H^\gamma$, and use spatial translation at order $\gamma$.
Pass to the frame using D01b (5). This argument does not need a derivative of the frame in $H^1$.

For the source telescope at a common cutoff $l$. With $\mu=2^l$, use
$[T]_{l,p}=\|T\|_p+\mu^{-1}\sum_{\alpha=0}^2\|\partial_\alpha T\|_p$ and
$\Delta_l T=T_l-T_{l-1}$ for approximants only. Set
$$
 \mathfrak A_l=\mathfrak A(s_l,Y_l),\qquad
 \Theta^{[l]}=J_1^i(s_l)\partial_i s_l,\qquad
 \mathcal S^{[l]}=\mathfrak A_l[D_l,\Theta^{[l]}].
$$
Use the solved expression even for the time slots. No graph equation for a truncation is used.
The bounds with $\Lambda_l$ from D01b §2 are
$$
\begin{array}{c|cc}
 T_l&[T_l]_{l,\infty}&[\Delta_l T]_{l,2}\\ \hline
 \mathfrak A_l&C&C\varepsilon\mu^{-1-\gamma}\\
 D_l&C\widetilde B^2&C\varepsilon\Lambda_l\mu^{-1-\gamma}\\
 \Theta^{[l]}&C\Lambda_l&C\varepsilon\mu^{-\gamma}.
\end{array} \tag{3}
$$
The middle column also holds for the preceding approximant. In detail,
$[q_l]_{l,2}\lesssim\varepsilon\mu^{-1-\gamma}$ follows from the slice bounds on $q,\partial_tq$.
For $\partial_i q_l$ add a factor $\mu$ by spatial Bernstein, including on $\partial_tq_l$.
The increments of $Y_l$ are products containing $q_l$. The first and third rows follow
by the product rule and the mean value formula, using the derivative bounds in D01b §2.

For the middle row apply D01b (4) in these scaled norms. At level $k$ one has
$[q_k]_{k,\infty}\lesssim\min(2^{-k/2}\widetilde B,\varepsilon 2^{-\gamma k})$ and
$[\partial s_k]_{k,\infty}+[\partial s_{k-1}]_{k,\infty}\lesssim\Lambda_k$.
In particular $[D_l]_{l,\infty}\lesssim\varepsilon\Lambda_l$ by iteration, since
$\sum_k[q_k]_{k,\infty}\lesssim\varepsilon$ and the scales increase.
For the bound by $\widetilde B^2$, (3)–(4) of D01b already give $\|D_l\|_\infty\lesssim B^2$.
Differentiate the recurrence
$D_k=(I_3-U_{s_k}\otimes q_k)D_{k-1}+\text{two products}$.
Its derivative satisfies the scalar recurrence with multiplicative factor
$1+C\|q_k\|_\infty$ and additive bound $C2^k\widetilde B^2$.
Indeed a derivative of the matrix costs $C\Lambda_k\lesssim 2^k$,
and the differentiated products cost $C(\Lambda_k^2+2^k\Lambda_k\|q_k\|_\infty)$.
Sum geometrically to bound $\partial D_l$. Finally put $q_l$ in the scaled $L^2$ norm
in (4) of D01b, using the alternative bound $C\varepsilon\Lambda_l$ on $D_{l-1}$.
This proves (3) without a pointwise bound on $\widetilde B$ independent of time.

With $\mathcal S^{[-1]}=0$ take the increment in each slot. Equation (3) gives
$$
 \mu^\gamma[\Delta_l\mathcal S^{[\cdot]}]_{l,2}
 \lesssim\varepsilon\big(\mu^{-1}\widetilde B^2\Lambda_l+
                 \mu^{-1}\Lambda_l^2+\widetilde B^2\big)
 \lesssim\varepsilon\widetilde B^2.
$$
For $\mu r\le1$ integrate the derivative on the spacetime segment, for $\mu r>1$
use the values at both ends. Translation preserves the measure and the segment stays
in $I$ for either sign of $\tau$. The sum of
$\mu^{-\gamma}\min(1,\mu r)$ is $O(r^\gamma)$. This proves the second line of (2)
with the time integral taken before the displacement supremum.
For purely spatial translations the same argument works at each time and (5) of D01b
controls the extra density. This gives the final line.

## 2. Recovering the differentiated graph

Take $I$ as in D01a with budget at $\lambda=2^j\ge2$. With $\psi$ to be specified below,
we show, for every measurable $D'\subset I$,
$$
 \|P_j(\Theta[e],\Theta,\partial q)\|_{L^4_{D'}L^\infty}
       \lesssim\varepsilon r^\gamma W_\lambda(|D'|).
 \tag{4}
$$
Here $\Theta[e]$ denotes the frame array. First note that $\|P_j w\|_2\lesssim\varepsilon r^\gamma$
by the first line of (2) and mean zero of the spatial block. For unrestricted kernel tails
the translation estimate holds with $|z|^\gamma$ at any spatial displacement by the same proof.
The same bound holds for the coordinate components by $H^\gamma$.
Thus Bernstein proves (4) when $\lambda|I|$ is bounded by any fixed constant.
On a longer $I$ use the two halves $I'$ of D01b. Again use Bernstein on any half
with $\lambda|D'\cap I'|\le1$.

For a fixed profile $K_1$ take $G_{K_1}[w]$ in D01b (8) on $I'$ with $J=I$.
The kernels of $\mathcal T[K_1]$ and $[\mathcal P_e,\mathcal T[K_1]]$ annihilate
constants. Subtract $w(P)$ in the undifferentiated terms and in the commutator, and
subtract $\mathcal S(P)$ in the first term of (8). Using (2) and the box majorants gives
$$
 \mathcal E_{I'}(G_{K_1}[w])\lesssim
  \|K_1\|_{C^1}\varepsilon r^\gamma\left(1+\int_I\widetilde B^2\right).
 \tag{5}
$$
For the source integrate at constant displacement before averaging over the box.
This is important because the time integral in (2) controls fixed translations only.
All other weighted terms use the pointwise translation bound and (7) of D01b.

Use D01b (11)–(13) with $w_P=w-w(P)$ and $D_*=C\varepsilon r^\gamma$.
The source kernel $H_{\widehat e}$ has zero spatial integral at every time.
Thus in (13) subtract $(\varrho\mathcal S)(t',x)$ at fixed $P,t'$ and apply the last line of (2).
Since $\int\psi=0$, the resulting identity is
$$
\begin{aligned}
 P_r^\psi w&=\varrho^{-1}\mathcal T[K_{\widehat e}]w+\mathcal R_w,\\
 \|\mathcal R_w(t)\|_2&\lesssim_\psi
  \varepsilon r^\gamma\left(\varepsilon r^\gamma+r\mathcal A_r(\widetilde B^2)(t)\right).
\end{aligned} \tag{6}
$$
This use of cancellation keeps a full factor $r^\gamma$ in the source. The integral in
(5) and the $L^1$ norm of $\widetilde B^2$ in (6) are bounded by the short-interval budget.

Choose a smooth nonnegative even unit mass bump supported in $|z|<1/4$ and let $\psi$ be
its negative Laplacian. Its convolution symbol is at least $|\xi|^2\cos(1/2)$ on
$1/2\le|\xi|\le2$. Hence $P_j=Q_\lambda P_r^\psi$ with a fixed smooth annular symbol
by division near the support. Apply $Q_\lambda$ in (6). The projected error costs
$C\varepsilon r^\gamma\lambda^{3/4}$ in $L^4_{I'}L^\infty$ by (14) of D01b and
$\lambda r^\gamma\le\lambda^{3/4}$.

Expand $K_{\widehat e}$ as in D01b §5. Each principal term has the form
$Q_\lambda(\varrho^{-1}z_\nu G_{K_\nu}[w] (e_a))$.
Commute the output through the coefficients at cost
$C\varepsilon\langle\nu\rangle\lambda^{1-\gamma}\sup_{I'}\|G_{K_\nu}[w]\|_2$
in $L^4_{I'} L^\infty$. For the other term use the one-form estimate D01b (1) and (5).
Sum the profile norms with weights $\langle\nu\rangle$ and add the two fourth powers.
This proves (4) for the frame components.

Finally the coordinate quantities are $A(q,e)\Theta[e]$ for bounded analytic coefficients,
since $\partial q=a_q^{-1}\Theta$. We have
$\|\Theta[e]\|_{L^{2/(1-\gamma)}}\lesssim\varepsilon$ by Sobolev on the coordinate
form and boundedness of the frame. Using the full kernel and D01b (5),
$$
 \|[P_j,A]\Theta[e]\|_\infty
 \lesssim [A]_{C^\gamma_x}\lambda^{1-2\gamma}
              \|\Theta[e]\|_{L^{2/(1-\gamma)}}
 \lesssim\varepsilon^2\lambda^{3/4-\gamma}.
$$
The power follows from the $L^{2/(1+\gamma)}$ norm of $|z|^\gamma$ times the scaled kernel.
This handles the remaining long pieces and proves (4).

## 3. Summing before propagating energy

On the given smooth $J$, $\mathcal I(J)$ is finite. Partition $J$ separately for each
$\lambda=2^j$ by successive masses $\delta\lambda^{-1/3}$ of $(1+B^2)\,dt$.
This counts arbitrarily many separated bursts with the same total mass. The count satisfies
$$
 m_j\le1+\delta^{-1}\lambda^{1/3}(|J|+\mathcal I(J)).
$$
Each piece meets both short-interval conditions. For $j\ge1$ recover $P_jq$ by applying
$\lambda^{-1}R_i(D_x/\lambda)$ to $P_j\partial_i q$ and summing $i=1,2$,
with $R_i(\zeta)=-i\zeta_i|\zeta|^{-2}$ cut off smoothly away from zero and infinity,
unchanged on the output annulus. The kernels have bounded $L^1$ mass. This also covers
the time component of $q$. Sum **fourth powers** of (4) on disjoint interiors.
At $j=0$ use the slice bound and Bernstein. We obtain
$$
\begin{aligned}
 \|P_jq\|_{L^4_JL^\infty}
 &\lesssim\varepsilon(1+\mathcal I(J))^{1/4}\lambda^{-1/6-\gamma},\\
 \|P_j(\partial q,\Theta)\|_{L^4_JL^\infty}
 &\lesssim\varepsilon(1+\mathcal I(J))^{1/4}\lambda^{5/6-\gamma}.
\end{aligned}
$$
In fact $3/4+(1/3)/4=5/6$. Tonelli and Hölder in time give
$$
 \mathcal I(J)
 \lesssim\varepsilon^2(1+\mathcal I(J))^{1/2}
              \sum_{j\ge0}2^{-2j(\gamma-1/3)} .
$$
When $\gamma>1/3$ the sum converges. With small $\varepsilon$ the inequality
$x\le C_\gamma\varepsilon^2(1+x)^{1/2}$ implies $x\lesssim_\gamma\varepsilon^2$
by separating $x\ge1$ from $x<1$. Insert this bound and sum a geometric series to get (1).
At $\gamma=3/8$ the slope decay is $13/24$, with $1/24$ to spare over $1/2$.
At $\gamma=1/3$ the displayed sum diverges. This calculation alone gives no assertion of
ill-posedness there and no gain at equality.
