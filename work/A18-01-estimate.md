# A18-01 · The order minus one quarter estimate

22 December 2026 · [Identity](A18-01-identity.md) · [Waves](A18-01-waves.md) · [Fields](A18-01-fields.md) · [Passage](A18-01-limit.md) · [Result](A18-01.md)

Use the smooth physical graphs in [A17](A17-01.md),
$r=3/4$, $s=7/4$, $\alpha=r-1=-1/4$. Normalize
$\|dz(0)\|_{H^r},\|dw(0)\|_{H^r}\le1$.
Let $V_z,V_w,E_z,E_w,j,l,\mathcal B$ be given by (I3)
and (V2). Constants allow the enlarged data bounds and fixed
profiles. We will prove
$$
 \boxed{\displaystyle
 \|d\mathcal B\|_{X_\alpha}
 +\|P(Y-\mathcal B)\|_{L^1_I H^\alpha}\lesssim 1 .} \tag{E1}
$$

## Products in the path norms

Besides [A16 (P1)–(P2)](A16-01-products.md) at positive orders
we need multiplication by a constant plus $X_s$ on $X_\alpha$.
For $f\in X_s,v\in X_\alpha$,
$$
 \|fv\|_{X_\alpha}\lesssim\|f\|_{X_s}\|v\|_{X_\alpha}.
 \tag{E2}
$$
The part of $f$ at least five indices below $P_i v$ costs
its uniform supremum, with output within a fixed distance of
$i$. If $P_i f$ is higher by at least five, use
$\|S_{i-5}v\|_\infty\lesssim 2^{(3/2-\alpha)i}\|v\|_{X_\alpha}$
and the same output support. After weighting, this gains
$2^{(3/2-s)i}$ on $2^{si}\|P_i f\|_{C_I L^2}$.
For comparable $i,j$ the spatial $L^1$ product at output
$k\le i+C$ costs
$$
 C2^{(3/2+\alpha)k-(s+\alpha)i}
       (2^{si}\|P_i f\|_{C_I L^2})
       (2^{\alpha j}\|P_j v\|_{C_I L^2}) .
$$
Take the output square sum first, since $3/2+\alpha>0$,
and sum the products by Cauchy–Schwarz. This also bounds the
ball. The same argument works on slices. For any family
bounded in the indicated norms the tail above $K$ of $fv$
is bounded by a constant times
$T_\alpha(K-C,v)+2^{-K/4}$, with $T$ from [A17](A17-01.md).
The slice version integrates for $v\in L^1_I H^\alpha$
with its integrated tail and the term
$2^{-K/4}\|v\|_{L^1_I H^\alpha}$.

We have
$$
 \|\partial^2 z,\partial^2 w,\partial F\|_{X_\alpha}\lesssim1 .
 \tag{E3}
$$
For all except $00$ on $z,w,q_c$ use one spatial derivative
of (W1). For $00$ solve $Pz=Pw=Pq_c=0$ using
$G^{00}=-n^{-2}$, (E2) on the mixed and spatial slots and
$C_I L^2\subset X_\alpha$ on the drift, since
$C^a\partial_a z$ is bounded by $C |F||dz|$ and similarly
for $w,q_c$. The last two factors are bounded in $C_I L^4$
by (W1). This calculation includes all time entries of
$\partial F$. It also shows that for uniformly small $X_r$
tails of $dz,dw,F$, the $X_\alpha$ tails in (E3) are uniformly
small. Use $T_\alpha(K,H)\lesssim 2^{\alpha K}\|H\|_{C_I L^2}$
for the drift.

Now $j,l$ are bounded in $X_r$ by (W1), (V1) and (P1).
The derivative of $\mathcal B$ in every slot has the
formula (I7) with the indicated derivative in place of $t$.
Products of first derivatives are bounded in $C_I L^2$
by $L^4$ twice. The remaining terms use (E3) and (E2)
with $V_z,V_w$ in $X_s$. In particular
$$
 \|\mathcal B\|_{X_r}+\|d\mathcal B\|_{X_\alpha}\lesssim1 .
 \tag{E4}
$$
The gradient here includes the initial velocity of the
correction. Its $X_\alpha$ tails are uniformly small under
the same tail condition as (E3).

## Terms without a frozen Hessian

Here $\sharp$ and $G$ in (I1) only contribute bounded
coefficients for the estimates with positive component norms.
From (W1), (W3) and (V1), every entry of
$$
 \mathcal K=(F,dz,dw,j,l,dV_z,dV_w,E_z,E_w)
$$
is bounded in $X_r$ and $L^3_I L^{21/4}$. Indeed $j,l$
use bounded $V_z,V_w$. For the errors interpolate
$C_I L^4$ and $L^1_I L^\infty$ to get $L^3_I L^6$,
then use the $C_I L^2$ bound. For $dV$ use (I3).
By spatial Sobolev and duality,
$$
H^{1/3}\subset L^{18/7},\qquad L^{7/4}\subset H^{-3/14},
 \qquad L^{126/73}\subset H^{-5/21}.
$$
Thus every cubic term in $\mathcal K$ is bounded in
$L^1_I H^{-3/14}$ since $3\cdot 4/21=4/7$.
For $(\partial E_z)l,(\partial E_w)j$ we have
$L^1_I H^{-5/21}$ since $7/18+4/21=73/126$
and $1/2+1/3<1$ in time.
By (I6) this handles $\mathcal C$, both terms with $PV$
and the last term of (I5). Indeed $|\partial U|+|C|\lesssim
|F|$ on the compact slope range.

## Terms with a frozen Hessian

First, for $E=E_z$ and $l=dw-FV_w$,
$$
 \|El\|_{L^1_I H^r}\lesssim1 . \tag{E5}
$$
For the low $E$ sum times the increment of $l$ in
the spatial telescope, pay $\|E(t)\|_\infty\|l(t)\|_{H^r}$
and sum with the output kernel $2^{r(k-i)}$ for $k\le i+C$.
For the increment $P_iE$ times the lower partial sum
through $i$ use
$$
\|S_i l\|_\infty\lesssim 2^{4i/7}\|l\|_{21/4},\qquad
 4/3-r-4/7=1/84 .
$$
The same kernel gives the slice cost
$C\|E\|_{H^{4/3}}\|l\|_{21/4}$, integrable by (V1)
and the bound for $\mathcal K$. For outputs above $K$
this part has the additional gain $2^{-K/84}$.
For the first part take the $X_r$ tail of $l$ above $K-C$
before integrating the supremum of $E$. In particular
$$
 \int_I T_r(K,(El)(t))\,dt
   \lesssim T_r(K-C,l)+2^{-K/84}. \tag{E6}
$$
Here the slice product in the integrand is $(El)(t)$.

At the frozen point from (I3)–(I5), for each spatial $i$
and spacetime $c$,
$$
 E\,\partial_{ic} g_1
 =\partial_i(E l_c)-(\partial_i E)l_c
                    +E(\partial_i V_w^d)F_{cd}. \tag{E7}
$$
The left uses the constant value of $V_w$ in $g_1$.
The right differentiates actual fields. The first term
uses (E5), the second uses the $18/7,21/4$ exponents,
and the third is cubic as above. For $00$ use
$$
 E\,\partial_{00}g_1=-(G^{00})^{-1}
   \left(\sum_{(b,c)\ne(0,0)}G^{bc} E\,\partial_{bc}g_1+C^c E l_c\right)
$$
since $P g_1=0$ with frozen coefficients $v_1$ in its
definition. The graph coefficients here and in (I5) multiply
$H^\alpha$ by (E2). Interchange $z,w$ for the other term.
This proves (E1) without assuming a multiplier bound on
$H^\alpha$ for a general error field $E$.

## Propagation

Use [A16 (1)](A16-01.md) at $\alpha$ on the initial
ordinary data $(-\mathcal B,-\partial_t\mathcal B)(0)$
and on the oriented homogeneous jumps of height zero,
velocity $P(Y-\mathcal B)/G^{00}$ at the jump time.
The division follows from $\mathcal L^\phi=a_* P$ and
$A^{00}=a_*G^{00}$, including the sign. The fixed smooth
graph formula follows from the jump in the time derivative
and [A15 (L3)–(L5)](A15-01-linear.md). There is no moving
height term. On either side of zero take the supremum on the
restricted interval in each output before Minkowski in
$\ell^2$. By (E1)–(E4),
$$
 \|dY\|_{X_\alpha}
 \lesssim \|d\mathcal B\|_{X_\alpha}
                  +\|P(Y-\mathcal B)\|_{L^1_I H^\alpha}\lesssim1 .
 \tag{E8}
$$
This is the smooth estimate, uniform in all frequency labels
and higher norms of the three data sets.
