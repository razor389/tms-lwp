# D09d · Subtraction for the second fundamental form

22 December 2026 · [Column estimate](D09-recovery.md) · [Propagation argument](D02-01.md)

## 1. The estimate needed in D02

Use D09b on the short interval $J$ and let
$w_a=\Theta(e_a,e_b)$ for a fixed $b$. The aim is to
recover $P_r^\psi w$ with a factor measuring increments of
$w$ in every error. Keep $1/3\le\sigma\le7/8$ for the
regularity of the column. In this part the time argument of
the kernel is written $\tau/r$.

Take $\mu_l=2^l$, $q_l=P_l q$. Define the sequence of D02 §2
on any one closed ambient interval of smooth existence containing
$J$, using that same interval for every supremum below,
$$
\begin{aligned}
 h_l&=\mu_l^{1+\sigma}\left(\sup_t\|q_l(t)\|_2+
   \mu_l^{-1}\sum_{\alpha=0}^2\sup_t\|\partial_\alpha q_l(t)\|_2\right),\\
 \Omega_j&=\sum_{l\ge0}2^{\sigma(j-l)}
                           \min(1,2^{l-j})h_l,\qquad
 \mathfrak d_j=r^\sigma\Omega_j .
\end{aligned} \tag{1}
$$
The letter $h$ without index denotes a displacement.
On the given smooth graph the sequence is finite in $\ell^2$.
We use no bound for it in terms of initial data.
By summing the two geometric tails,
$\|(\Omega_j)_{j\ge1}\|_{\ell^2}\lesssim\|(h_l)_{l\ge0}\|_{\ell^2}$
uniformly on the stated range of $\sigma$. In particular the
ball at $l=0$ is included. The time suprema are taken inside
the square sum.

**Claim.** With $A=e^{(j)}(P)$, $d=\varepsilon r^{1/3}$ and
$U_j(t)=\|U_{S_jq(t)}\|_\infty$, the array satisfies
$$
\begin{aligned}
 P_r^\psi w&=\varrho^{-1}\mathcal T[K_A]w+\mathcal R_j,\\
 \|\mathcal R_j(t)\|_2
    &\lesssim_\psi \mathfrak d_j
         \big(U_j(t)d+d^2+r\mathcal A_r(B^2)(t)\big),\quad t\in J'.
\end{aligned} \tag{2}
$$
This implies D02 (13) for its fixed spatial test and
$\varepsilon=E$. Here we can use $B^2$ in the last term.
We need spacetime translations of the field and only
**spatial** translations of its weighted source.

## 2. The two translations

Write $\delta_h w(P)=w(P+h)-w(P)$, $\mathcal S=\mathcal P_e w$.
For all constant $|h|=|(\tau,y)|\le C_0r$ the bounds are
$$
\begin{aligned}
 \sup_{t,t+\tau\in J}\|\delta_h w(t)\|_2&\lesssim \mathfrak d_j,\\
 \|\delta_{(0,y)}(\varrho\mathcal S)(t)\|_2
                                      &\lesssim \mathfrak d_j B(t)^2,\qquad t\in J .
\end{aligned} \tag{3}
$$
To see the source structure, differentiate both slots of
$\Theta(e_a,e_b)$. The terms differentiating $\Theta$ vanish
after the two contractions in $\mathcal P_e$, since
$\mathbf D\Theta$ is totally symmetric and
$\operatorname{tr}_{\mathbf g}\Theta=0$. Indeed differentiating
the ambient decomposition of $\partial^2 X$ and taking
the normal component in commuting coordinate directions
gives Codazzi. In coordinates one may also use
$\partial_\alpha a_q=-a_q U_q^\mu\partial_\alpha q_\mu$
and $\mathbf\Gamma^\mu_{\alpha\beta}=U_q^\mu\partial_\alpha q_\beta$.
The trace identity is minimality. What remains is the trace
and antisymmetrization in $c,a$ of
$$
 \Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b).
$$
The Gram derivative in D08a §4 expresses the full frame
derivative as a linear function of $D_{\alpha,\infty}$ with
smooth coefficients in $q,Y_\infty$. Consequently
$\varrho\mathcal S=\mathfrak A(q,Y_\infty)[D_{\infty},\Theta]$
with a smooth bilinear map in the last two slots. Incorporate
$\varrho$ in the coefficient before taking increments.

At level $l$ put $s_l=S_lq$ and use $Y_l,D_l,e^{(l)}$ of
D08a, with $D_l$ the array of $D_{\alpha,l}$. Use the solved
expression for the second form,
$$
 \Theta^{[l]}=J_1^i(s_l)\partial_i s_l,\qquad
 w_a^{[l]}=\Theta^{[l]}(e_a^{(l)},e_b^{(l)}),\qquad
 F_l=\mathfrak A(s_l,Y_l)[D_l,\Theta^{[l]}].
$$
Here $J_1^i$ is obtained from $\Theta=a_q\partial q$ by
substituting $\partial_t q=J^i(q)\partial_iq$ in its time
row. The actual derivative $\partial_t s_l$ is still used in
$D_l$. These arrays converge to $\Theta,w,\varrho\mathcal S$
respectively by smooth convergence. No equation is imposed
on $s_l$. Use zero initial values at $l=-1$ for the three
arrays and $\Delta_l$ for the increment from the previous level.

## 3. Scaled estimates at a fixed time

Write $\mu=\mu_l$ and use
$$
 [f]_{l,p}=\|f(t)\|_p+\mu^{-1}\sum_{\alpha=0}^2
                  \|\partial_\alpha f(t)\|_p,\qquad
 [f]^x_{l,p}=\|f(t)\|_p+\mu^{-1}\sum_{i=1}^2\|\partial_i f(t)\|_p .
$$
By (1), $[q_l]_{l,2}\le\mu^{-1-\sigma}h_l$.
An additional spatial derivative costs $C\mu$, also on
$\partial_t q_l$. Let $L_l^0=\min(\mu^{1/2}B(t),\varepsilon\mu^{2/3})$.
D08a gives $\|\partial s_l\|_\infty\lesssim L_l^0$.
Spatial Bernstein gives
$[\partial_i s_l]_{l,\infty}+[\partial s_l]^x_{l,\infty}
\lesssim L_l^0$. All these bounds hold with $l-1$ on the
field and $l$ on the norm, except the individual block estimate.

For a fixed smooth coefficient in $s_l,Y_l$ the $[\,\cdot\,]_{l,\infty}$
norm is bounded. Its increment in $[\,\cdot\,]_{l,2}$ costs
$C\mu^{-1-\sigma}h_l$ by the product for $Y_l$ in D08a (4)
and the integral mean value formula. Each transition increment
contains $q_l$ and the other factors have bounded scaled norms.
This applies to $e^{(l)}$ as well. Since $L_l^0\lesssim\mu$,
the product rule gives
$$
 [\Theta^{[l]}]_{l,\infty}\lesssim L_l^0,\qquad
 [\Delta_l\Theta^{[\cdot]}]_{l,2}
     +[\Delta_l w^{[\cdot]}]_{l,2}\lesssim\mu^{-\sigma}h_l .
 \tag{4}
$$

For the connection we need just one scaled **spatial**
derivative. We claim
$$
 [D_l]^x_{l,\infty}
      \lesssim\min(B(t)^2,\varepsilon L_l^0),\qquad
 [\Delta_l D]^x_{l,2}\lesssim\mu^{-1-\sigma}h_l L_l^0 .
 \tag{5}
$$
To prove the first bound iterate D08a (5). At step $k$ use
the spatial norm at $k$ and $d_k=\|q_k(t)\|_\infty$.
The old norm can only decrease on changing the scale from
$k-1$ to $k$. By Bernstein on $q_k$ the multiplicative
factor is at most $1+C d_k$, keeping the identity matrix
separate. For the additive term use spatial Bernstein on
$\partial s_k,\partial s_{k-1}$, including the time entries.
Its size is at most
$$
 C d_k\big(\|\partial s_k(t)\|_\infty+
                          \|\partial s_{k-1}(t)\|_\infty\big).
$$
The sum costs $CB(t)^2$ by D08a (3). It also costs
$C\varepsilon L_l^0$ since $\sum d_k\lesssim\varepsilon$
and $L_k^0\le L_l^0$ for $k\le l$. The product of the
multiplicative factors is bounded. In the difference formula
for $\Delta_l D$ put $q_l$ in $[\,\cdot\,]^x_{l,2}$.
The other factors involving derivatives are $D_{l-1}$ or
$\partial s_l,\partial s_{l-1}$, each costing at most $C L_l^0$.
This proves (5) without estimating $\partial_t^2 s_l$.

In $F_l$ increment the coefficient, the connection, then
the second form. Using (4)–(5) gives
$$
 [\Delta_l F]^x_{l,2}
 \lesssim\mu^{-\sigma}h_l
     \big(\mu^{-1}B^2L_l^0+\mu^{-1}(L_l^0)^2+B^2\big)
 \lesssim\mu^{-\sigma}h_l B(t)^2 . \tag{6}
$$
In this step estimating $\delta_y\varrho$ separately by
$O(\varepsilon r^{1/3})$ would miss the $r^\sigma$ gain
when $\sigma>1/3$.

For $\mu r\le1$ integrate the corresponding derivative of
each increment on the segment. For $\mu r>1$ use the two
values. In (4) the time segment stays in $J$. In (6) the
segment is spatial and $B(t)$ stays fixed. The resulting sum
has coefficient
$$
 \sum_{l\ge0}\mu_l^{-\sigma}\min(1,r\mu_l)h_l=\mathfrak d_j .
$$
This proves (3), including $l=0$ and both time orientations.
No time translation of the source is asserted in (3).

## 4. Using spatial cancellation before estimating

Take $w_P=w-w(P)$ in D09b (4). The first line of (3)
supplies $D_*\lesssim \mathfrak d_j$. The remaining source D09b (3)
has, by D09a (7), the exact form
$$
 \mathcal U(P)=\int H_{A,r}(\tau,y)
       \big((\varrho\mathcal S)(t+\tau,x+y)
                 -(\varrho\mathcal S)(t+\tau,x)\big)\,dy\,d\tau .
$$
The subtraction is made at each $P,t+\tau$ before taking
absolute values. Dependence of $A$ on $x$ causes no error
since $A$ is fixed throughout the $y$ integral. Now majorize
by $C_\psi r\mathcal B_r(h)$ and use the second line of (3)
at fixed displacement. D09b (8) gives
$\|\mathcal U(t)\|_2\lesssim_\psi \mathfrak d_j r\mathcal A_r(B^2)(t)$.
Combining with D09c (1) and dividing by $\varrho(P)$ proves (2).

This checks the recovery step in D02 §6. The separate
commutator estimate there also uses spacetime translations
of $\mathcal S$ in $L^1_tL^2_x$. The proof of (6) above
uses spatial derivatives and does not replace that input.
Propagation of the sequence from data remains a separate question.
