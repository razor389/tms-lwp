# D11b · The time derivative of the Codazzi source

22 December 2026 · [Energy](D11-energy.md) · [Original increments](D02-01.md) · [High frequencies](D06-tests.md)

## 1. The exact source and its approximants

Assume D11a (1) and keep its notation. All estimates below
are on a single slice. For one fixed column $b$ write
$w_a=\Theta(e_a,e_b)$ and set
$$
 \mathcal S=\mathcal P_e w
     =\big(m^{ca}e_c w_a,\ e_c w_a-e_a w_c\big).
$$
This is the system for the scalar entries in the frame.
There are **two** differentiated frame slots, unlike the
one-form system of D11a (9). By Codazzi and minimality the
terms with $\mathbf D\Theta$ drop out. The source is the
$m^{ca}$ trace and the difference in $c,a$ of
$$
 \Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b).
 \tag{1}
$$
We use either $F_{\rm src}=\mathcal S$ or
$F_{\rm src}=\varrho\mathcal S$, including the density
in the coefficient from the outset.

For each $k\ge0$ let
$D_{\alpha,k}=\partial_\alpha Y_k+
(U_{s_k}\otimes\partial_\alpha s_k)Y_k$ and let $D_k$ be
the array over $\alpha$. With $v=s_k$, $v_-=s_{k-1}$,
$Y_-=Y_{k-1}$, D08a (5) gives
$$
\begin{aligned}
 D_{\alpha,k}&=(I_3-U_v\otimes q_k)D_{\alpha,k-1}\\
   &\quad+\big(a_{v_-}^2(H_vq_k)\otimes\partial_\alpha v_-
           -a_v^2(H_v\partial_\alpha v)\otimes q_k\big)Y_- ,
 \qquad D_{-1}=0 .
\end{aligned} \tag{2}
$$
In particular the connection increment retains an undifferentiated
$q_k$. The matrix $H_v$ in (2) raises a spacetime covector.
For $\mathsf G_k=Y_k^T\mathbf g_vY_k$ one has
$$
 \partial_\alpha\mathsf G_k
 =D_{\alpha,k}^T\mathbf g_vY_k+Y_k^T\mathbf g_vD_{\alpha,k}.
$$
This follows by differentiating the metric, or by the
tangential projection in D08a §4. Consequently
$\mathbf D^v_\alpha e^{(k)}=D_{\alpha,k} C_k+Y_k\partial_\alpha C_k$
depends linearly on $D_{\alpha,k}$ with smooth coefficients
in $v,Y_k$. This describes the complete derivative, including
the skew part used in (1).

Let $\Theta^{[l]}=J_1^i(s_l)\partial_i s_l$ be the expression
obtained from $a_q\partial q$ by substituting the solved
equation for its time row and then evaluating at $s_l$.
Set
$$
 w^{[l]}=\Theta^{[l]}[e^{(l)}],\qquad
 F_l=\mathfrak A(s_l,Y_l)[D_l,\Theta^{[l]}].
 \tag{3}
$$
The first expression means evaluation on both frame slots.
The second uses the bilinear map just derived from (1), with
the optional factor $\varrho_{s_l}$. These are exactly the
approximants of D02 §3. In (2) the time derivative is
$\partial_t s_k=S_k\partial_t q$ throughout. Substituting a
solved equation for the truncated slope there would change
the approximants. Neither (1) nor minimality is asserted on
the truncated graph. By smooth convergence, (3) tends to
$w,F_{\rm src}$, respectively. Start all three arrays in
(3), including $\Theta^{[l]}$, at zero at level $-1$.

## 2. Two estimates at each cutoff

Use $\Delta_l$ for an increment of approximants from $l-1$
to $l$. Write
$$
\begin{aligned}
 [V]_{l,p}&=\|V(t)\|_p+\mu_l^{-1}
                         \sum_{\alpha=0}^2\|\partial_\alpha V(t)\|_p,\\
 b_l&=\mu_l^{-\sigma}h_l,\qquad
 \mathcal T_l(t)=\sum_{m>l}\mu_m^2\|q_m(t)\|_2^2 .
\end{aligned}
$$
Here $b_l$ is a numerical sequence. The optical lapse $b$
does not enter. Recall that $h_l$ uses the entire interval $J$.
We claim
$$
\begin{aligned}
 [\Delta_l w^{[\cdot]}]_{l,2}&\lesssim b_l,\\
 [\Delta_l F]_{l,2}&\lesssim b_l\big(B^2+\mu_l^{-1}B E^6\big),\\
 [\Delta_l F]_{l,2}&\lesssim B^2\big(b_l+\mathcal T_l(t)\big).
\end{aligned} \tag{4}
$$
For the value and spatial derivatives alone the bound is
$C B^2 b_l$. The first two lines imply D02 (7).
The third will remove the additive term after summation.
D11d shows why it is necessary to distinguish the two bounds.

Here are some common estimates. Fix $l$ and write $\mu=\mu_l$,
$L_l=\min(\mu^{1/2}B,E\mu^{2/3})$. In the scaled norms,
$[q_l]_{l,2}\le\mu^{-1}b_l$. Also
$$
\begin{aligned}
 [\partial_i s_l]_{l,\infty}+[\partial_i s_{l-1}]_{l,\infty}
       &\lesssim L_l,\\
 [\Delta_l\Theta^{[\cdot]}]_{l,2}
   +[\Delta_l w^{[\cdot]}]_{l,2}&\lesssim b_l,\qquad
 [\Theta^{[l]}]_{l,\infty}+[\Theta^{[l-1]}]_{l,\infty}
       \lesssim L_l .
\end{aligned} \tag{5}
$$
Indeed a further spatial derivative costs $C\mu$ on the
blocks and on their time derivatives by spatial Bernstein.
D11a (3)–(4) show that smooth coefficients in $s_l,Y_l$
have bounded scaled $L^\infty$ norm. Their increments cost
$C\mu^{-1}b_l$ in the scaled $L^2$ norm, since the transition
difference contains $q_l$ and the other factors are bounded
in the scaled norm. Use the integral mean value formula and
the product rule in (3), with $L_l\lesssim\mu$. The same
reasoning applies to the density. A separate $C^{1/3}$
estimate on its difference would lose the higher orders
$\sigma>1/3$.

## 3. Differentiating the connection

For $k\le l$ the undifferentiated recurrence gives
$$
 \|D_k\|_\infty\lesssim \min(B^2,E L_k). \tag{6}
$$
The first bound uses D08a (3), (6). The second follows by
summing $C d_i L_i$ for $i\le k$ and using $\sum d_i\lesssim E$.
The products of transitions are bounded.

For one calculation that will be used twice, suppose the
second derivatives entering the differentiated recurrence
obey, with $d\ge0$ independent of $k$,
$$
 \|\partial^2 s_k\|_\infty\lesssim\mu_k\mu^{1/2}B+d
                       \qquad(0\le k\le l). \tag{7}
$$
The calculation also applies to a designated part of the
second derivatives if the others are estimated separately,
since they enter linearly. All first derivatives are kept.
For spatial differentiation alone (7) holds with $d=0$
by D11a (4) and spatial Bernstein, including the mixed terms.

Differentiate (2). The leading term is the transition matrix
times $\partial D_{k-1}$. The other terms cost in $L^\infty$
at most
$$
 C\big(L_k\|D_{k-1}\|_\infty+L_k^2+
             d_k(\mu_k\mu^{1/2}B+d)\big).
$$
Here $\|\partial q_k\|_\infty\lesssim L_k$ by differencing
D11a (4). When the second derivative occurs, $q_k$ is still
undifferentiated. Sum using (6), $\sum_{k\le l}L_k^2\lesssim L_l^2$,
$\sum_{k\le l}\mu_kd_k\lesssim L_l$ and
$\sum_k d_k\lesssim\min(B,E)$. The derivative cost is at most
$$
 C\big(L_l\mu^{1/2}B+\min(B,E)d\big).
$$
Define
$$
 R_l=\mu^{1/2}B+\mu^{-1}d,\qquad
 V_l=B^2+\mu^{-1}B d .
$$
Since $L_l\le\mu^{1/2}B$ and $L_l\lesssim E\mu$,
we have
$$
\begin{aligned}
 [D_l]_{l,\infty}+[D_{l-1}]_{l,\infty}
       &\lesssim\min(V_l,E R_l),\\
 [\Delta_l D]_{l,2}&\lesssim\mu^{-1}b_l R_l .
\end{aligned} \tag{8}
$$
For the last line subtract $D_{\alpha,l-1}$ in (2) at
$k=l$ and place the factor $q_l$ in scaled $L^2$.
The other differentiated arrays are $D_{l-1}$ or
$\partial s_l,\partial s_{l-1}$. Their scaled norms
are bounded by $C R_l$ using (7)–(8).

Subtract the products in (3) one factor at a time. The costs
of the coefficient, connection and second form increments
are bounded in total by
$$
 C b_l\big(\mu^{-1}V_l L_l+
                  \mu^{-1}R_l L_l+V_l\big)\lesssim b_l V_l . \tag{9}
$$
This proves the spatial claim and reduces the time derivative
to the treatment of (7).

## 4. The two time derivatives of the actual slope

Differentiate $\partial_t q=J^i(q)\partial_iq$ and put the
second derivative in divergence form as in D06a (4),
$$
\begin{aligned}
 q_{tt}&=\partial_i(J^iJ^j\partial_j q)+\mathcal R,\\
 \mathcal R&=dJ^i[q_t]\partial_i q-dJ^i[\partial_i q]q_t
      =\mathfrak B(q)[\partial_xq,\partial_xq].
\end{aligned} \tag{10}
$$
The last expression uses the exact equation once more.
The matrices need not commute. The low projection $S_k$ of
the divergence costs $C\mu_k^{3/2}B$ in $L^\infty$ by the
proof of D11a (4) applied to $J^iJ^j$ and one output
derivative. This uses no higher norm or time budget.

**An estimate with a single block on the right.** For every
dyadic $N\ge1$, split $\partial_x q$ at $N$ in (10).
The low part costs $C N^{1/2}B$ in $L^\infty$ and the upper
part costs $CE N^{-1/3}$ in $L^2$. Dominate the product
by the sum of the squares and use the absolute projection
kernel. This gives
$$
 \|S_k\mathcal R\|_\infty
 \lesssim N B^2+\mu_k^2 E^2 N^{-2/3}.
$$
As in D06d §2, for $0<B\le\mu_k E$ take
$N\simeq(\mu_k E/B)^{6/5}$. Both terms cost
$$
 C(\mu_k^{3/2} B)^{4/5}(E^6)^{1/5}
       \lesssim \mu_k^{3/2} B+E^6 .
$$
For $B>\mu_k E$ the full $L^1$ input costs $C\mu_k^2 E^2$
after projection, bounded by $C\mu_k^{3/2}B$. For $B=0$ the
slope on this slice is zero. Thus (7) holds with $d=E^6$.
Equation (9) gives the second line of (4).

**An estimate retaining both high inputs.** For the increment
at $l$, use the same splitting point $l$ for every $k\le l$.
Separate
$$
 \mathcal R_{>l}=\mathfrak B(q)
     [\partial_x(q-s_l),\partial_x(q-s_l)] .
$$
Each other product in $\mathcal R$ has one factor
$\partial_x s_l$ in $L^\infty$ and the other bounded by
$CE$ in $L^2$. Therefore
$$
\begin{aligned}
 \|S_k(\mathcal R-\mathcal R_{>l})\|_\infty
      &\lesssim\mu_k E\mu^{1/2}B ,\\
 \|S_k \mathcal R_{>l}\|_2
      &\lesssim\mu_k\|\partial_x(q-s_l)\|_2^2
       \lesssim\mu_k\mathcal T_l(t).
\end{aligned} \tag{11}
$$
These are the $L^2$ to $L^\infty$ and $L^1$ to $L^2$ costs
of $S_k$ in dimension two. The second line uses finite
overlap on the inputs. Neither estimate commutes the
coefficient through the projection.

With the second line of (11) set aside, (7) applies to the
remaining terms with $d=0$. For the omitted part, (2)
places $S_k\mathcal R_{>l}$ or $S_{k-1}\mathcal R_{>l}$
next to an undifferentiated $q_k$ and bounded matrices.
The sum in $\partial_tD_l$ or $\partial_tD_{l-1}$ costs
at most
$$
 C\sum_{k\le l}d_k\mu_k\mathcal T_l(t)
          \lesssim L_l\mathcal T_l(t)
          \qquad\text{in }L^2_x .
$$
Multiply by (5) and estimate the two endpoints of the
increment separately. The cost in the scaled derivative
of $\Delta_l F$ is $C\mu^{-1}L_l^2\mathcal T_l(t)$.
Together with (9) this proves the last line of (4).
The two upper frequencies have paid for the derivative
through their own $L^2$ norms.
