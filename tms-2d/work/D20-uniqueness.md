# D20a · Uniqueness in the ordinary trace class

23 December 2026 · [Question](D20.md) · [Construction](D19-construction.md) · [Current](D17-geometry.md)

## 1. Small data in a fixed chart

Use one normalized harmonic graph chart at $|p|\le A_1$,
$Q_p\ge q_1>0$, as in the conventions at the end. Put
$I=[-1,1]$, $\mathcal H^s=H^s_x\times H^{s-1}_x$ and
$G[t]=(G,G_t)(t)$. Use $dt,dx$ on the full spatial plane.
Write
$$
 \mathcal J(v)=\varrho_v U_v,\qquad
 q[D]=(D_1,\partial_xD_0),\qquad E_0=\|q[D]\|_{H^{4/3}} .
$$

**Proposition.** Assume the common smooth lifespan of D14a,
the smooth stability estimate D18a (1) and the construction
of D19a. There is $c>0$ depending only on the plane bounds
and fixed cutoffs such that the following holds.
For $D\in\mathcal H^{7/3}$ with $E_0<c$, let $F$ be
the constructed solution on $I$. On any closed subinterval
$J\subset I$ containing zero let $G$ be a timelike graph
with
$$
\begin{aligned}
 G[\,\cdot\,]&\in C(J,\mathcal H^{7/3}),\qquad G[0]=D,\\
 q&=dG,\qquad \partial_\alpha\mathcal J^\alpha(q)=0
              \quad\text{in distributions on the interior}.
\end{aligned} \tag{1}
$$
Then $G[t]=F[t]$ throughout $J$. No spacetime estimate,
approximation property or bound for $G_{tt}$ is imposed
on $G$. Only the initial perturbation slope is small.

Consequently the construction in this chart gives local
well-posedness at every real $s\ge7/3$, with uniqueness
already in (1). The statement is conditional on the
preceding smooth estimates. Localization to general
timelike data is a separate problem.

For the shortest proof read §§2–4 here and D20g.
D20b–c give a proof by smooth restarts with an explicit
truncation estimate. D20d gives a quantitative
comparison for graphs with a source, including a version
with weaker time regularity under a smallness bound on
the whole segment. D20e–f test the sharp size of the
spatial projection error.

## 2. Recovering the time derivative from the current

Work first on a segment from zero on which
$E=\sup\|q(t)\|_{H^{4/3}}\le d_0$, with $d_0$ small.
Write $q_{\rm t}=G_t$. The momentum and the spatial
gradient form the state
$$
\begin{aligned}
 \mathcal M(v)&=(-\mathcal J^0(v)+\mathcal J^0(0),v_1,v_2),\\
 \partial_t\mathcal M(q)
     &=\big(\partial_i\mathcal J^i(q),
                        \partial_1q_{\rm t},\partial_2q_{\rm t}\big).
\end{aligned} \tag{2}
$$
The second line is distributional. Its last rows follow
from commuting distributional derivatives. The constant
in the first row of $\mathcal M$ makes the momentum
square integrable on the plane.

Here is an explicit inverse which retains the shift.
Let $P=p+C^Tv$ be the physical slope and set
$c_p=n_p/\sqrt{Q_p}$. Then
$$
\begin{aligned}
 P_{\rm sp}&=p_{\rm sp}+D_p v_{\rm sp},\\
 P_0&=p_0+n_p v_{\rm t}+(D_p\beta_p)\cdot v_{\rm sp},\\
 \mathcal J^0(v)&=-c_p P_0/\sqrt{Q(P)} .
\end{aligned} \tag{3}
$$
Indeed $H_v=C(m+P\otimes P)^{-1} C^T$ and
$\ell+v=C^{-T}P$. Hence $U_v=Cm^{-1}P/Q(P)$, with
$\varrho_v=\sqrt{Q(P)/Q_p}$. Given $\mathcal M(v)$,
read off $v_{\rm sp}$ and put
$$
 R=\frac{p_0}{\sqrt{Q_p}}+\frac{\mathcal M_0(v)}{c_p},
 \qquad P_0=\frac{R\sqrt{1+|P_{\rm sp}|^2}}{\sqrt{1+R^2}} .
$$
This inverts the timelike branch with the correct sign.
Recover $v_{\rm t}$ from (3). The inverse is smooth with
uniform derivatives near zero and sends zero to zero.

In particular D17a (2) gives
$$
 D\mathcal J(v)=\varrho_v a_v^2 H_v,\qquad
 \partial_{v_{\rm t}}\mathcal M_0(v)
                  =-\varrho_v a_v^2 H_v^{00}\gtrsim1 .
$$
The density in this derivative uses the normalized chart.

## 3. Multipliers and the chain rule up to the faces

For $0<\delta\le1/3$ let $r=1+\delta$. For a scalar
or matrix coefficient $B$ put
$$
 \|B\|_{\mathcal B_\delta}=\|B\|_\infty+
           \|\partial_xB\|_{L^{2/(1-\delta)}} .
$$
For $-1\le\alpha\le1$,
$$
       \|Bf\|_{H^\alpha}\lesssim_\delta
                    \|B\|_{\mathcal B_\delta}\|f\|_{H^\alpha}.
 \tag{4}
$$
Indeed the product rule at order one uses
$H^1\subset L^{2/\delta}$ by the spatial embeddings
of D16b §1. Use interpolation with order zero and
duality for the transpose. Equivalently the two
nonnegative orders give a summable matrix
$\min_{a=0,1}2^{(\alpha-a)(k-l)}$ from input $l$
to output $k$ at $0<\alpha<1$.

If $B=B(v)$ is smooth on the coefficient ball,
$v\in H^r$, then $B(v)$ depends continuously on $v$
in $\mathcal B_\delta$ by the chain rule,
$H^r\subset L^\infty$ and $H^\delta\subset L^{2/(1-\delta)}$.
The rule follows by smoothing in space and passing in
$L^2$ and the indicated gradient space. Furthermore
$B(v)-B(0)$ depends continuously on $v$ in $H^r$.
Use (4) on $DB(v)\partial_i v$ in $H^\delta$ and
the mean value bound in $L^2$. All statements apply
to the inverse from §2.

Now take $\delta=1/3$. Both $\mathcal M(q)$ and
$\mathcal J(q)-\mathcal J(0)$ are continuous into
$H^{4/3}$. By (2), $\mathcal M(q)$ is $C^1$ into
$H^{1/3}$. Indeed subtract the time primitive of the
continuous right hand side. The difference has zero
distributional derivative, hence is constant, with
the same identity at the faces by continuity.

For $M=\mathcal M(q)$ and $\Psi=\mathcal M^{-1}$ use
$$
 \frac{q(t+h)-q(t)}h=
 \int_0^1 D\Psi\big(M(t)+\theta(M(t+h)-M(t))\big)\,d\theta
                     \ \frac{M(t+h)-M(t)}h .
$$
For $d_0$ small the segments stay in the inverse chart.
The multiplier converges in $\mathcal B_{1/3}$ and
the quotient on the right in $H^{1/3}$. Thus $q$
is $C^1$ into $H^{1/3}$ with the time chain rule,
also one-sided at both faces.

## 4. The solved system

Use the same chain rule for $\mathcal J(q)$. Now (1)
and the gradient constraint give
$$
\begin{aligned}
 0&=\varrho_q a_q^2 H_q^{\alpha\beta}\partial_\alpha q_\beta,\\
 0&=H_q^{00}\partial_t q_{\rm t}
                  +2H_q^{0i}\partial_i q_{\rm t}
                  +H_q^{ij}\partial_i q_j .
\end{aligned} \tag{5}
$$
Here and below the spatial indices are summed. The
denominators in solving (5) are bounded away from zero
on the small ball. Their inverses act by (4). Thus
in $C H^{1/3}$,
$$
 \partial_t q=\mathsf A^i(q)\partial_i q,\qquad
 \mathsf A^i(v)=
 \begin{pmatrix}
 -2H_v^{0i}/H_v^{00}&-H_v^{ij}/H_v^{00}\\
 \delta_l^i&0
 \end{pmatrix}. \tag{6}
$$
This is precisely D14a (4). The last two rows give
$\partial_t q_l=\partial_l q_{\rm t}$, and the spatial
curl vanishes since $q_{\rm sp}=\partial_xG$.

Write $A^i$ for the first row and
$$
        B(q)=A^i(q)\partial_i q,\qquad V(q)=(q_{\rm t},B(q)).
$$
Consequently $\partial_t(G[t])=V(q(t))$. In particular
$G_{tt}$ has the continuous $H^{1/3}$ trace $B(q)$
up to the faces. The following two bounds also hold for
arbitrary slopes $q,\widetilde q$ in a fixed small
$H^{4/3}$ ball, for $0<b<1$,
$$
\begin{aligned}
 \|\mathsf A^i(q)\partial_i q\|_{H^{1/3}}
       +\|V(q)\|_{\mathcal H^{4/3}}
      &\lesssim\|q\|_{H^{4/3}},\\
 \|V(q)-V(\widetilde q)\|_{\mathcal H^b}
      &\lesssim_b\|q-\widetilde q\|_{H^b}.
\end{aligned} \tag{7}
$$
Use (4) at $1/3$ and at $b-1$ on the differentiated
difference. For the other term pair against $\psi\in H^{1-b}$.
Hölder uses $q-\widetilde q$ in $L^{2/(1-b)}$,
$\partial_x\widetilde q$ in $L^2$ and $\psi$ in $L^{2/b}$.
This proves (7) including the negative order needed for
the velocity.
